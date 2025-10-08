import morse_talk as mtalk
from rich.table import Table
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console= Console()

def text_morse(text : str):
    return mtalk.encode(text.lower())

def morse_text(morse_code):
    return mtalk.decode(morse_code)


def show_menu():
    table=Table(title="MORSE-CODE TRANSLATOR",title_style='bold cyan')
    table.add_column("Option",justify='center',style='bold cyan')
    table.add_column("Description",justify='center',style='bold green')
    table.add_row('1','Text to Morse code')
    table.add_row('2','Morse code to Text')
    table.add_row('3','EXIT')
    console.print(table)

console.print("WELCOME TO  THE MORSE CODE TRANSLATOR")
while True:
    show_menu()
    choice = Prompt.ask("Choose an option",choices=['1','2','3'],default="1")

    if choice == "1":
        text =Prompt.ask("Enter the Text you want!")
        morse = text_morse(text)
        console.print(Panel(f"Morse code: \n{morse}",style="cyan"))

    if choice == "2":
        text =Prompt.ask("Enter the Morse you want!")
        morse = morse_text(text)
        console.print(Panel(f"Decode Text: \n{morse}",style="cyan"))

    if choice  == "3":
        console.print("[bold red]EXITING![/bold red]")
        break