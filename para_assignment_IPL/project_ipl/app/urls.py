from django.urls import path
from .views import (
    MatchesPerYearView,
    MatchesWonPerTeamView,
    ExtraRunsPerTeamView,
    TopEconomicalBowlersView,
)

urlpatterns = [
    path('matches-per-year/', MatchesPerYearView.as_view(), name='matches-per-year'),
    path('matches-won-per-team/', MatchesWonPerTeamView.as_view(), name='matches-won-per-team'),
    path('extra-runs-per-team/<int:year>/', ExtraRunsPerTeamView.as_view(), name='extra-runs-per-team'),
    path('top-economical-bowlers/<int:year>/', TopEconomicalBowlersView.as_view(), name='top-economical-bowlers'),
]