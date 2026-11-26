import csv 
import os

FILE = 'sports.csv'

def read_data():
  if not os.path.exists(FILE):
    return []
  with open(FILE, mode='r', newline='', encoding = 'utf-8-sig') as f:
    reader = csv.reader(f)
    return list(reader)

def write_data(rows):
  with open(FILE, mode='w', newline='', encoding='utf-8-sig') as f:
    writer = csv.writer(f)
    writer.writerows(rows)

def add_player():
  rows = read_data()
  header = ['player_id', 'name', 'team', 'matches', 'points']
  if not rows:
    rows.append(header)

  pid = input("enter player id: ").strip()
  for r in rows[1:]:
    if r and r[0].strip() == pid:
      print("player id already exists !!")
      return

  name = input("Enter Name: ")
  team = input("Enter Team: ")
  matches = input("Enter Matches: ")
  points = input("Enter Points: ")

  rows.append([pid, name, team, matches, points])
  write_data(rows)
  print("player added successfully!")

def display_players():
  rows = read_data()
  if(len(rows) <= 1):
    print("no records to see :>")
    return
  print("\n--------All Players-----------")
  for r in rows:
    print(r)


def search_player():
  rows = read_data()
  if len(rows) <= 1:
    print("no records to see :>")
    return
  
  pid = input("enter player id to search: ").strip()

  found = False
  for r in rows[1:]: 
    if r and r[0].strip() == pid:
      print("player found! ", r, " :D ")
      found  = True
      break
  if not found:
    print("player not found.... :]")

def update_player():
  rows = read_data()
  if len(rows) <= 1:
    print("no records to update here.....")
    return

  pid = input("Enter Player ID to update: ").strip()
  found = False
  for i in range(1, len(rows)):
    if rows[i] and rows[i][0].strip() == pid:
      print("player found! :D .... enter new details....")
      name = input("Enter Name: ")
      team = input("Enter Team: ")
      matches = input("Enter Matches: ")
      points = input("Enter Points: ")
      rows[i] = [pid, name, team, matches, points]
      write_data(rows)
      print("Player updated successfully! xD")
      found = True
      break

  if not found:
    print("sorry player not found..... :}")


def delete_player():
  rows = read_data()
  if len(rows) <= 1:
    print("no records to delete here! ;D")
    return

  pid = input("enter player id to delete: ").strip()
  new_rows = [rows[0]]
  deleted_row = []
  found = False
  for r in rows[1:]:
    if r and r[0].strip() == pid:
      deleted_row = r
      found = True
    else:
      new_rows.append(r)
  if found:
    write_data(new_rows)
    print("player deleted! :>")
    print(deleted_row)
  else :
    print("player not found here....")

def main_menu():
  while True:
    print("\n.......... SPORTS MANAGEMENT SYSTEM.........")
    print("1. Add Player")
    print("2. Display Players")
    print("3. Search Player")
    print("4. Update Player")
    print("5. Delete Player")
    print("6. Exit")

    choice = input("choose operation from 1-6: ").strip()
    if choice == '1':
        add_player()
    elif choice == '2':
        display_players()
    elif choice == '3':
        search_player()
    elif choice == '4':
        update_player()
    elif choice == '5':
        delete_player()
    elif choice == '6':
        print("Arigatou gozaimasu!")
        break
    else:
        print("Invalid choice....told you to enter between 1 and 6 :}")

if __name__ == "__main__":
  main_menu()