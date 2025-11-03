from django.db import models

class Match(models.Model):
    season = models.IntegerField()
    city = models.CharField(max_length=100,null=True, blank=True)
    date = models.DateField(null=True)
    team1 = models.CharField(max_length=100,null=True, blank=True)
    team2 = models.CharField(max_length=100,null=True, blank=True)
    toss_winner = models.CharField(max_length=100,null=True, blank=True)
    toss_decision = models.CharField(max_length=50,null=True, blank=True)
    result = models.CharField(max_length=50,null=True, blank=True)
    dl_applied = models.IntegerField()
    winner = models.CharField(max_length=100, null=True, blank=True)
    win_by_runs = models.IntegerField()
    win_by_wickets = models.IntegerField()
    player_of_match = models.CharField(max_length=100,null=True, blank=True)
    venue = models.CharField(max_length=200,null=True, blank=True)
    umpire1 = models.CharField(max_length=100,null=True, blank=True)
    umpire2 = models.CharField(max_length=100,null=True, blank=True)

    def __str__(self):
        return f"{self.team1} vs {self.team2} ({self.season})"


class Delivery(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE)
    inning = models.IntegerField()
    batting_team = models.CharField(max_length=100,null=True, blank=True)
    bowling_team = models.CharField(max_length=100,null=True, blank=True)
    over = models.IntegerField()
    ball = models.IntegerField()
    batsman = models.CharField(max_length=100,null=True, blank=True)
    bowler = models.CharField(max_length=100,null=True, blank=True)
    wide_runs = models.IntegerField()
    bye_runs = models.IntegerField()
    legbye_runs = models.IntegerField()
    noball_runs = models.IntegerField()
    penalty_runs = models.IntegerField()
    batsman_runs = models.IntegerField()
    extra_runs = models.IntegerField()
    total_runs = models.IntegerField()

    def __str__(self):
        return f"{self.match.id} - {self.bowling_team} vs {self.batting_team}"
