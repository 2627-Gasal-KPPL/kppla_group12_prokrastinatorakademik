# Menghitung statistik harian

import habit_manager
import tracker

def build_daily_stats(data, today):
    stats = []
    for habit in data["habits"]:
        if habit["type"] == habit_manager.NUMERIC:
            progress = tracker.get_progress(data, habit["id"], today)
            stats.append({
                "name": habit["name"],
                "type": habit["type"],
                "progress": progress,
                "target": habit["target"],
                "achieved": progress >= habit["target"],
            })
        else:
            stats.append({
                "name": habit["name"],
                "type": habit["type"],
                "progress": None,
                "target": None,
                "achieved": tracker.is_done(data, habit["id"], today),
            })
    return stats

# sum jumlah habit tercapai
def count_achieved(stats):
    return sum(1 for s in stats if s["achieved"]), len(stats)
