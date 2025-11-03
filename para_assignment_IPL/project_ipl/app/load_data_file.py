import pandas as pd
from app.models import Match, Delivery
from datetime import datetime

def load_data():
    matches_df = pd.read_csv('C:/Users/sumit/Documents/para_assignment_IPL/matches.csv')
    deliveries_df = pd.read_csv('C:/Users/sumit/Documents/para_assignment_IPL/deliveries.csv')

    for _, row in matches_df.iterrows():
        try:
            date_value = datetime.strptime(str(row['date']), "%d-%m-%Y").date()
        except ValueError:
            # If already correct format
            date_value = row['date']
        Match.objects.create(
            id=row['id'],
            season=row['season'],
            city=row['city'],
            date=date_value,
            team1=row['team1'],
            team2=row['team2'],
            toss_winner=row['toss_winner'],
            toss_decision=row['toss_decision'],
            result=row['result'],
            dl_applied=row.get('dl_applied', 0),
            winner=row['winner'],
            win_by_runs=row.get('win_by_runs', 0),
            win_by_wickets=row.get('win_by_wickets', 0),  
            player_of_match=row.get('player_of_match'),
            venue=row.get('venue'),
            umpire1=row.get('umpire1'),
            umpire2=row.get('umpire2'),
        )

    print("Matches data loaded successfully!")

    for _, row in deliveries_df.iterrows():
        Delivery.objects.create(
            match_id=row['match_id'],
            inning=row['inning'],
            batting_team=row['batting_team'],
            bowling_team=row['bowling_team'],
            over=row['over'],
            ball=row['ball'],
            batsman=row['batsman'],
            bowler=row['bowler'],
            wide_runs=row['wide_runs'],
            bye_runs=row['bye_runs'],
            legbye_runs=row['legbye_runs'],
            noball_runs=row['noball_runs'],
            penalty_runs=row['penalty_runs'],
            batsman_runs=row['batsman_runs'],
            extra_runs=row['extra_runs'],
            total_runs=row['total_runs'],
        )

    print("Deliveries data loaded successfully!")