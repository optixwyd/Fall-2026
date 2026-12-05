#AI DISCLOSURE: I used AI to help me understand the assignment by providing an example output. I also asked it for resources I
#could study to better understand the assignment. Last, I used AI to help me progress when I felt stuck.
import os
import pickle
import tkinter
from tkinter import filedialog
from urllib.request import urlopen


LOG_FILE = "learning_log.txt"
CONTACTS_FILE = "contacts.dat"

#For the AI-Resistant Requirement, I went with Choice A.
#I chose to do practice exams  which tracks time spent answering exam-style questions.
#Many times when studying, I look for available practice exams to gain an understanding
#of what I may encounter on a test, so this is the reasoning behind my design choice.
RESOURCE_TYPES = ["Book", "Video", "Website", "AI Tool", "Course", "Practice Exams"]


class InvalidRatingError(Exception):
    pass


def add_resource(filename):
    title = input("Resource title: ")
    for number, resource_type in enumerate(RESOURCE_TYPES, start=1):
        print(f"{number}. {resource_type}")

    choice = int(input("Resource type number: "))
    if not 1 <= choice <= len(RESOURCE_TYPES):
        print("Choose a resource type from the list.")
        return

    try:
        hours = float(input("Hours studied: "))
        rating = int(input("Rating (1-5): "))
    except ValueError:
        print("Enter a number for hours and a whole number for the rating.")
        return

    if not 1 <= rating <= 5:
        raise InvalidRatingError("Rating must be between 1 and 5.")

    resource_type = RESOURCE_TYPES[choice - 1]
    with open(filename, "a", encoding="utf-8") as log:
        # Put the title last so the title itself can contain commas.
        log.write(f"{hours},{rating},{resource_type},{title}\n")
    print("Resource saved.")


def read_log(filename):
    if not os.path.isfile(filename):
        print("The learning log does not exist yet.")
        if input("Create it? (y/n): ").strip().lower() == "y":
            with open(filename, "a", encoding="utf-8"):
                pass
            print("Learning log created.")
        return []

    entries = []
    with open(filename, "r", encoding="utf-8") as log:
        for line in log.readlines():
            if line.strip():
                hours, rating, resource_type, title = line.rstrip("\n").split(",", 3)
                entries.append((title, resource_type, float(hours), int(rating)))
    return entries


def history(entries):
    lines = []
    for title, resource_type, hours, rating in entries:
        lines.append(f"{title} | {resource_type} | {hours:g} hours | {rating}/5")
    return "\n".join(lines) or "No resources logged yet."


def statistics(entries):
    count = len(entries)
    total_hours = sum(entry[2] for entry in entries)
    total_rating = sum(entry[3] for entry in entries)
    average = f"{total_rating / count:.1f}" if count else "N/A"
    return (
        f"Resources logged: {count}\n"
        f"Total study hours: {total_hours:g}\n"
        f"Average rating: {average}"
    )


def html_between(html, tag):
    lower_html = html.lower()
    start = lower_html.find(f"<{tag}")
    if start == -1:
        return ""
    content_start = html.find(">", start) + 1
    end = lower_html.find(f"</{tag}>", content_start)
    return html[content_start:] if end == -1 else html[content_start:end]


def read_webpage():
    url = input("Website URL: ").strip()
    if not url.lower().startswith(("http://", "https://")):
        print("Enter a URL starting with http:// or https://.")
        return

    try:
        with urlopen(url, timeout=10) as page:
            html = page.read().decode("utf-8", errors="replace")
    except (OSError, ValueError) as error:
        print(f"Could not open the website: {error}")
        return

    title = html_between(html, "title").strip() or "No title found"
    body = html_between(html, "body") or html

    # Keep text outside HTML tags.
    pieces = [part.partition(">")[2] for part in body.split("<")[1:]]
    pieces.insert(0, body.partition("<")[0])
    preview = " ".join(" ".join(pieces).split())
    print(f"Page title: {title}")
    print(f"Page preview: {preview[:200]}")


def learning_contacts():
    choice = input("1. Add contact\n2. View contacts\nSelect: ")
    if choice not in ("1", "2"):
        print("Choose 1 or 2.")
        return

    contacts = []
    if os.path.isfile(CONTACTS_FILE):
        with open(CONTACTS_FILE, "rb") as file:
            contacts = pickle.load(file)
    else:
        print("No contacts file yet. Save a contact to create it.")

    if choice == "1":
        name = input("Name: ")
        email = input("Email: ")
        interest = input("Learning interest: ")
        contacts.append({"name": name, "email": email, "interest": interest})
        with open(CONTACTS_FILE, "wb") as file:
            pickle.dump(contacts, file)
        print("Contact saved.")
    else:
        for contact in contacts:
            print(f"{contact['name']} | {contact['email']} | {contact['interest']}")


def choose_file(save):
    root = tkinter.Tk()
    root.withdraw()
    try:
        if save:
            return filedialog.asksaveasfilename(
                parent=root, title="Save learning report", defaultextension=".txt"
            )
        return filedialog.askopenfilename(parent=root, title="Open learning log")
    finally:
        root.destroy()


def main():
    log = LOG_FILE
    while True:
        print("""
1. Add resource
2. View learning history
3. View statistics
4. Read webpage
5. Learning contacts
6. Open log
7. Save report
0. Exit""")
        choice = input("Select: ")
        if choice == "0":
            break
        try:
            if choice == "1":
                add_resource(log)
            elif choice == "2":
                print(history(read_log(log)))
            elif choice == "3":
                print(statistics(read_log(log)))
            elif choice == "4":
                read_webpage()
            elif choice == "5":
                learning_contacts()
            elif choice == "6":
                filename = choose_file(False)
                if filename:
                    entries = read_log(filename)
                    log = filename
                    print(history(entries))
            elif choice == "7":
                filename = choose_file(True)
                if filename:
                    protected_files = [os.path.abspath(path) for path in (log, LOG_FILE, CONTACTS_FILE)]
                    if os.path.abspath(filename) in protected_files:
                        print("Choose a separate file for the report.")
                    else:
                        entries = read_log(log)
                        with open(filename, "w", encoding="utf-8") as report:
                            report.write(history(entries) + "\n\n" + statistics(entries))
                        print("Report saved.")
            else:
                print("Choose an option from the menu.")
        except InvalidRatingError as error:
            print(error)
        except ValueError:
            print("Check the number you entered or the format of the log.")
        except FileNotFoundError:
            print("The file or folder could not be found.")
        except PermissionError:
            print("Permission denied.")
        except (OSError, EOFError, pickle.UnpicklingError, tkinter.TclError) as error:
            print(f"Could not complete the operation: {error}")
        finally:
            print("-" * 35)


if __name__ == "__main__":
    main()
