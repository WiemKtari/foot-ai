def build_player_prompt(player_data: dict) -> str:
    """
    Builds a structured scouting report prompt for a single player.
    player_data: dictionary of player features
    """
    prompt = f"""
You are a professional football scout. Your task is to analyze the following player's statistics and write a structured, concise, and insightful scouting report.

Use the following sections in your report:
- Player Overview
- Key Strengths
- Areas for Improvement
- Tactical Intelligence
- Physical & Technical Profile
- Mentality & Consistency
- Career Projection & Potential
- Final Recommendation

Here is the player's data:

### Player Identity
- Name: {player_data.get('player_name', 'N/A')}
- Date of Birth: {player_data.get('date_of_birth', 'N/A')}
- Height: {player_data.get('height', 'N/A')} cm
- Citizenship: {player_data.get('citizenship', 'N/A')}
- Position: {player_data.get('position', 'N/A')} ({player_data.get('main_position', 'N/A')})
- Dominant Foot: {player_data.get('foot', 'N/A')}
- Current Club: {player_data.get('current_club_name', 'N/A')}

### Club Career Performance
- Matches: {player_data.get('total_matches', 'N/A')}
- Minutes: {player_data.get('total_minutes', 'N/A')}
- Goals: {player_data.get('goals', 'N/A')}
- Assists: {player_data.get('assists', 'N/A')}
- Goal Contributions per Match: {player_data.get('goal_contribution_per_match', 'N/A')}
- Cards: {player_data.get('cards_total', 'N/A')} (Yellow: {player_data.get('yellow_cards', 'N/A')}, 2nd Yellow: {player_data.get('second_yellow_cards', 'N/A')}, Red: {player_data.get('direct_red_cards', 'N/A')})
- Clean Sheet Ratio: {player_data.get('clean_sheet_ratio', 'N/A')}
- Consistency Index: {player_data.get('consistency_index', 'N/A')}

### National Team Performance
- National Matches: {player_data.get('total_national_matches', 'N/A')}
- National Goals: {player_data.get('total_national_goals', 'N/A')}
- Goals per Match: {player_data.get('goals_per_national_match', 'N/A')}
- National Teams Played For: {player_data.get('num_teams_played_nationally', 'N/A')}

### Market Value
- Latest MV: {player_data.get('latest_market_value', 'N/A')} (Date: {player_data.get('latest_market_value_date', 'N/A')})
- Highest MV: {player_data.get('highest_market_value', 'N/A')} (Date: {player_data.get('highest_market_value_date', 'N/A')})

Please generate a professional scouting report including insights and key stats.
"""
    return prompt
