import csv
import shutil

shutil.copyfile("card_template.typst", "cards.typst")

with open('card_information.csv') as card_info, open("cards.typst", "a") as output:
    for row in csv.reader(card_info, delimiter=','):
        output.write(f'#card("{row[0]}", {row[1]}, {row[2]}, {row[3]}, {row[4]})\n')
