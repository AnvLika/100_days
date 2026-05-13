# from turtle import Turtle, Screen
# timmy = Turtle()
# my_screen = Screen()
# print(my_screen.canvwidth)
#
#
#
#
"""documentation https://pypi.org/project/prettytable/ """

from prettytable import PrettyTable
from prettytable.colortable import ColorTable, Themes

table = PrettyTable()
from  prettytable import PrettyTable

table = PrettyTable()
table = ColorTable(theme=Themes.OCEAN)

table.field_names = ['Pokemon name', 'Type']
table.add_row(['Pikachu','Electric'])
table.add_row(['Squirtle','Water'])
table.add_row(['Charmander', 'Fire'])


'''second way to add data to the table'''
# table.add_column('Pokemon name ',['Pikachu','Squirtle','Charmander'])
# table.add_column('Type',['Electric','Water','Fire'])


'''format the table'''
table.align["Pokemon name"] = "l"
print(table)

