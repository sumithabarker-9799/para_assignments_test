from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Count, Sum
from .models import Match, Delivery

class MatchesPerYearView(APIView):
    def get(self, request):
        data = Match.objects.values('season').annotate(matches=Count('id')).order_by('season')
        return Response(data)


class MatchesWonPerTeamView(APIView):
    def get(self, request):
        data = Match.objects.values('season', 'winner').annotate(wins=Count('winner')).order_by('season')
        return Response(data)


class ExtraRunsPerTeamView(APIView):
    def get(self, request, year):
        matches = Match.objects.filter(season=year)
        deliveries = Delivery.objects.filter(match__in=matches)
        data = deliveries.values('bowling_team').annotate(extra_runs=Sum('extra_runs')).order_by('-extra_runs')
        return Response(data)


class TopEconomicalBowlersView(APIView):
    def get(self, request, year):
        matches = Match.objects.filter(season=year)
        deliveries = Delivery.objects.filter(match__in=matches)
        bowlers = deliveries.values('bowler').annotate(
            total_runs=Sum('total_runs'),
            total_balls=Count('ball')
        )
        for b in bowlers:
            b['economy'] = round(b['total_runs'] / (b['total_balls'] / 6), 2)
        sorted_data = sorted(bowlers, key=lambda x: x['economy'])[:10]
        return Response(sorted_data)