import argparse

from taskflow import tasks as tk
from taskflow.storage import load_tasks, save_tasks


def build_parser():
    parser = argparse.ArgumentParser(prog="taskflow",
                                     description="Gestionnaire de tâches")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="ajouter une tâche")
    p_add.add_argument("title")
    p_add.add_argument("--priority", default="normale")

    p_list = sub.add_parser("list", help="lister les tâches")
    p_list.add_argument("--pending", action="store_true")
    
    sub.add_parser("stats", help="afficher les statistiques")
    p_del = sub.add_parser("delete", help="supprimer une tâche")
    p_del.add_argument("id", type=int)

    p_done = sub.add_parser("done", help="terminer une tâche")
    p_done.add_argument("id", type=int)

    p_search = sub.add_parser("search", help="chercher par mot-clé")
    p_search.add_argument("keyword")

    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    data = load_tasks()
    if args.command == "add":
        task = tk.add_task(data, args.title, args.priority)
        save_tasks(data)
        print(f"Tâche #{task['id']} ajoutée : {task['title']}")
    elif args.command == "list":
        for t in tk.list_tasks(data, args.pending):
            mark = "x" if t["done"] else " "
            print(f"[{mark}] #{t['id']} {t['title']} ({t['priority']})")
    elif args.command == "search":
        for t in tk.search_tasks(data, args.keyword):
            print(f"#{t['id']} {t['title']}")        
    elif args.command == "delete":
        tk.delete_task(data, args.id)
        save_tasks(data)
        print(f"Tâche #{args.id} supprimée")
    elif args.command == "done":
        tk.complete_task(data, args.id)
        save_tasks(data)
        print(f"Tâche #{args.id} terminée")        

    elif args.command == "stats":
        s = tk.stats(data)
        print(f"Total : {s['total']} | Terminées : {s['done']} | Restantes : {s['pending']}")
if __name__ == "__main__":
    main()
