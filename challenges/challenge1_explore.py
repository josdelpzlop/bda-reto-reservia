"""Challenge 1 · Know the database.

Run:  python -m challenges.challenge1_explore
When you have the answers, write them in answers.json.
"""
from lib.connection import query
import json

def main() -> None:
    # Starting point: which tables exist.
    print(query("select table_name from information_schema.tables where table_schema = 'public'"))
    # TODO: explore. query("select ...") gives you a polars DataFrame.
    
    # Total number of users
    numusers = query("select COUNT(id) from users").item()
    # print(numusers)

    # The different plans
    differentplans = query("select distinct(plan) from users")["plan"].to_list()
    # print(differentplans)

    # The date of the first event.
    firsteventdate = str(query("select ts from events where id=1").item())
    # print(firsteventdate)    

    # Import into answers.json
    answers = {
        "n_users": int(numusers),
        "plans": differentplans,
        "first_event": firsteventdate
    }

    with open("answers.json", "w", encoding="utf-8") as f:
        json.dump(answers, f, indent=4, ensure_ascii=False)

    print("Answers saved.")    

if __name__ == "__main__":
    main()
