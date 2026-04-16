"""def max(x,y):
    if x<y:z=y
    else:z=x
    return z

m1=max(67,80)
print(m1)"""
'''import  random

print("hallo! I'm friend!")
user_name= input ('Enter name:')
print(f'hello, {user_name}. Priatno poznakomitca')

def show_menu():
    print("\nБот")
    print(f'{user_name}.Выбери что то:\n '
          f'1-Игры\n'
          f'2-Настройки\n'
          f'3-Убежать\n')
def game_menu():
    print(f'{user_name}.Выбери что то:\n '
          f'1-Угадай число\n'
          f'2-Большее число (на скорость)\n'
          f'3-Крестики-нолики\n'
          f'4-Камень-ножницы-бумага\n'
          f'5-Выйти\n')

def kamen_nognitc_bymaga():
    items=['Камень','Ножницы','Бумага']
    print(f'{user_name}.Выбери что то из етого :\n'
          f'1-{items[0]}\n'
          f'2-{items[1]}\n'
          f'3-{items[2]}\n')
    index=int(input(': '))
    item=items[index-1]
    print(f'Вы выбрали: {item}')
    bot_index = random.randint(0,len(items)-1)
    bot_intem=items[bot_index]
    print(f'Бот выбрал {bot_intem}')

    if bot_intem==item:
        print('Ничья')
    elif ((bot_intem=='Бумага' and item== 'Ножницы') or
          (bot_intem == 'Камень' and item == 'Бумага') or
          (bot_intem == 'Ножницы' and item == 'Камень')):
        print('Вы победили')
    else:
        print('Вы проиграли ')

def gues_number():
    bot_number =random.randint(1,100)
    while True:
        user_namber =int(input("Введите число: "))
        if user_namber > bot_number:
            print("Число бота меньше")
        elif user_namber < bot_number:
            print("Число бота больше")
        else:
            print("Вы победили")
            break







while True:
    show_menu()
    choice=int(input(f'{user_name},vuberi: '))
    if choice==1:

        while True:
            game_menu()
            choice_two = int(input(f"{user_name},Выбери один из вариантов: "))
            if choice_two == 4:
                kamen_nognitc_bymaga()
            elif choice_two==3:
                pass
            elif choice_two==2:
                pass
            elif choice_two==1:
               gues_number()



    elif choice==2:
        pass
    elif choice==3:
        print("ББ")'''







from tkinter import *
from tkinter.messagebox import showinfo

def on_click(event):
    root.configure(bg='lightblue')


root = Tk()
root.title('Вікно виконання проєкту')
root.geometry('400x200+400+200')


showinfo('Інформаційне вікно', 'Я використовую вікна повідомлень')


root.bind('<Button-1>', on_click)

root.mainloop()




