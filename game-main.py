from random import randint
import os

#ФЛАГ ДЛЯ БЕСКОНЕНОГО ЦИКЛА
OK = 0

#Переменная смотрит за кем сейчас ход(ЕСЛИ 1 - Х, ЕСЛИ 0 - О)
step = 1

#СЧЕТЧИК ДЛЯ ПРАВИЛЬНОЙ НУМЕРОВКИ ПОЛЯ
count_for_place = 0

#СЧЕТЧИК ПОБЕДЫ(0 - нет победы)
count_win = 0

#ДЛЯ СТАТИСТИКИ В ФАЙЛЕ
os.makedirs("моя_папка", exist_ok=True)
static_for_game = 'моя_папка/static.txt'
count_win_x = 0
count_win_o = 0
empthy_win = 0
win_player = 0
win_comp = 0

#ВЫВОДИТ ИГРОВОЕ
def print_static_file(count_win_x, count_win_o, empthy_win, win_player, win_comp, static_for_game):
    with open(static_for_game, 'w', encoding= 'UTF-8') as fileobject:
        fileobject.write(f'Победа за X: {count_win_x} раз\n')
        fileobject.write(f'Победа за O: {count_win_o} раз\n')
        fileobject.write(f'Ничья: {empthy_win} раз\n')
        fileobject.write(f'Победил над компьютером: {win_player} раз\n')
        fileobject.write(f'Победил комп: {win_comp} раз\n')


def print_place(massive, count_for_place):
    for i in range(len(massive)):
            print(end = ' ')
            print(i+1, end='')
    print()
    
    for element_m in massive:
        count_for_place += 1
        print(count_for_place, end = ' ')
        for element in element_m:
             print(element, end = ' ')
        print()
    count_for_place = 0

def check_win(massive, len_massive_massive, count_win, step_now):
    if step_now == 1:
        step_now_1 = 'X'
    if step_now == 0:
        step_now_1 = 'O'
    for num_row in range(len(massive)):
        for _ in range(len_massive_massive):
            if massive[num_row][_] == step_now_1:
                count_win += 1
            else:
                count_win = 0
        if count_win >= len(massive):
            return True
        
        for _ in range(len_massive_massive):
            if massive[_][num_row] == step_now_1:
                count_win += 1
            else:
                count_win = 0
        if count_win >= len(massive):
            return True

    count_for_win_check = 0
    for num_row in range(len(massive)):
        if massive[num_row][count_for_win_check] == step_now_1:
            count_win += 1
        else:
            count_win = 0
        count_for_win_check += 1
    if count_win >= len(massive):
            return True
    
    count_for_win_check = 0
    for num_row in range(len(massive)):
        if massive[num_row][num_row] == step_now_1:
            count_win += 1
        else:
            count_win = 0
    if count_win >= len(massive):
        return True
    
    for num_row in range(len(massive)):
        if massive[num_row][len(massive) - 1 - count_for_win_check] == step_now_1:
            count_win += 1
        else:
            count_win = 0
        count_for_win_check += 1
    if count_win >= len(massive):
        return True
    for num_row in range(len(massive)):
        for _ in range(len_massive_massive):
            if massive[num_row][_] == 'X' or massive[num_row][_] == 'O':
                count_win += 1
            else:
                count_win = 0
        if count_win == len(massive)*len(massive):
            return('Ничья')
    

#ИГРА С ДРУГОМ    
def game_step(step, place_game, count_for_place, setting_place, count_win):
    global count_win_x, count_win_o, empthy_win
    try:
        while True: 
            if step == 1:
                print('Ход X')
                print_place(place_game, count_for_place)
                step_player = input('Делайте ход: ')
                for index in step_player.split(' '):
                    if count_for_place == 0:
                        index_1 = int(index)
                    else:
                        index_2 = int(index)
                    count_for_place += 1
                count_for_place = 0
                if place_game[index_1 - 1][index_2 - 1] == 'X' or place_game[index_1 - 1][index_2 - 1] == 'O':
                    print('Извините, но эта ячейка уже занята')
                    count_for_place = 0
                else:
                    place_game[index_1 - 1][index_2 - 1] = 'X'
                    print_place(place_game, count_for_place)
                    count_for_place = 0
                    step = 1

                if check_win(place_game, setting_place, count_win, step) == True:
                    print(f'Победил X')
                    count_win_x += 1
                    break
                elif check_win(place_game, setting_place, count_win, step) == 'Ничья':
                    print(f'Ничья!')
                    empthy_win += 1
                    break
                step = 0
        
            elif step == 0:
                print('Ход О')
                print_place(place_game, count_for_place)
                step_player = input('Делайте ход: ')
                for index in step_player.split(' '):
                    if count_for_place == 0:
                        index_1 = int(index)
                    else:
                        index_2 = int(index)
                    count_for_place += 1
                if place_game[index_1 - 1][index_2 - 1] == 'X' or place_game[index_1 - 1][index_2 - 1] == 'O':
                    print('Извините, но эта ячейка уже занята')
                    count_for_place = 0
                else:
                    place_game[index_1 - 1][index_2 - 1] = 'O'
                    print_place(place_game, count_for_place)
                    count_for_place = 0
                    step = 0
                if check_win(place_game, setting_place, count_win, step) == True:
                    print(f'Победил O')
                    count_win_o += 1
                    break
                elif check_win(place_game, setting_place, count_win, step) == 'Ничья':
                    print(f'Ничья!')
                    empthy_win += 1
                    break
                step = 1
    except ValueError:
        print('Буквы писать нельзя')

#ИГРА С КОМПОМ    
def game_step_comp(step, place_game, count_for_place, setting_place, count_win, game_simvol_player):
    global win_player, win_comp, empthy_win
    if game_simvol_player == 'X':
        comp_simvol_player = 'O'
    else:
        comp_simvol_player = 'X'
    try:
        while True: 
            if step == 1 and game_simvol_player == 'X':
                print('Ход игрока(X)')
                print_place(place_game, count_for_place)
                step_player = input('Делайте ход: ')
                for index in step_player.split(' '):
                    if count_for_place == 0:
                        index_1 = int(index)
                    else:
                        index_2 = int(index)
                    count_for_place += 1
                if place_game[index_1 - 1][index_2 - 1] == 'X' or place_game[index_1 - 1][index_2 - 1] == 'O':
                    print('Извините, но эта ячейка уже занята')
                    count_for_place = 0
                else:
                    place_game[index_1 - 1][index_2 - 1] = 'X'
                    print_place(place_game, count_for_place)
                    count_for_place = 0
                    step = 1

                if check_win(place_game, setting_place, count_win, step) == True:
                    print(f'Победил игрок(X)')
                    win_player += 1
                    break
                elif check_win(place_game, setting_place, count_win, step) == 'Ничья':
                    print(f'Ничья!')
                    empthy_win += 1
                    break
                step = 0
        
            elif step == 0 and game_simvol_player == 'O':
                print('Ход игрока(O)')
                print_place(place_game, count_for_place)
                step_player = input('Делайте ход: ')
                for index in step_player.split(' '):
                    if count_for_place == 0:
                        index_1 = int(index)
                    else:
                        index_2 = int(index)
                    count_for_place += 1
                if place_game[index_1 - 1][index_2 - 1] == 'X' or place_game[index_1 - 1][index_2 - 1] == 'O':
                    print('Извините, но эта ячейка уже занята')
                    count_for_place = 0
                else:
                    place_game[index_1 - 1][index_2 - 1] = 'O'
                    print_place(place_game, count_for_place)
                    count_for_place = 0
                    step = 0
                if check_win(place_game, setting_place, count_win, step) == True:
                    print(f'Победил игрок(O)')
                    win_player += 1
                    break
                elif check_win(place_game, setting_place, count_win, step) == 'Ничья':
                    print(f'Ничья!')
                    empthy_win += 1
                    break
                step = 1

            if step == 1 and comp_simvol_player == 'X':
                print('Компьютерный ход(X)')
                print_place(place_game, count_for_place)
                perfect = 0
                while perfect == 0:
                    index_1 = randint(1,len(place_game))
                    index_2 = randint(1,len(place_game))
                    if place_game[index_1 - 1][index_2 - 1] == 'X' or place_game[index_1 - 1][index_2 - 1] == 'O':
                        perfect = 0
                    else:
                        place_game[index_1-1][index_2-1] = comp_simvol_player
                        print(f'Компьютер сделал шаг в ячейке {index_1} {index_2}')
                        print_place(place_game, count_for_place)
                        perfect = 1
                step = 1
                count_for_place = 0

                if check_win(place_game, setting_place, count_win, step) == True:
                    print(f'Победил компьютер(X)')
                    win_comp += 1
                    break
                elif check_win(place_game, setting_place, count_win, step) == 'Ничья':
                    print(f'Ничья!')
                    empthy_win += 1
                    break
                step = 0
        
            elif step == 0 and comp_simvol_player == 'O':
                print('Компьютерный ход(O)')
                print_place(place_game, count_for_place)
                perfect = 0
                while perfect == 0:
                    index_1 = randint(1,len(place_game))
                    index_2 = randint(1,len(place_game))
                    if place_game[index_1 - 1][index_2 - 1] == 'X' or place_game[index_1 - 1][index_2 - 1] == 'O':
                        pass
                    else:
                        place_game[index_1-1][index_2-1] = comp_simvol_player
                        print(f'Компьютер сделал шаг в ячейке {index_1} {index_2}')
                        print_place(place_game, count_for_place)
                        perfect = 1

                if check_win(place_game, setting_place, count_win, step) == True:
                    print(f'Победил компьютер(O)')
                    win_comp += 1
                    break
                elif check_win(place_game, setting_place, count_win, step) == 'Ничья':
                    print(f'Ничья!')
                    empthy_win += 1
                    break
                step = 1
    except ValueError:
        print('Нельзя писать буквы')


def game(count_for_place, count_win):
    try:
        setting_place = int(input('Выберите размер игрового поля: '))
        if setting_place < 2:
            print('Недопустимый размер поля')
            setting_place = 3
        place_game = [['.' for _ in range(setting_place)] for _ in range(setting_place)]
        print('Размер выбран: ')
        print_place(place_game, count_for_place)
        choice_game = int(input('Как вы будете играть?(Выберите цифру)\n1.С другом\n2.Против компьютера\n'))
        if choice_game > 2:
            print('Недопустимое значение')
            choice_game = int(input('Как вы будете играть?(Выберите цифру)\n1.С другом\n2.Против компьютера\n'))
        game_simvol = input('За кого вы будете играть?(X или O)\n')
        if game_simvol == 'X' or game_simvol == 'O':
            pass
        else:
            print('Вы указали недопустимую сторону игры')
            choice_game = int(input('Как вы будете играть?(Выберите цифру)\n1.С другом\n2.Против компьютера\n'))
            game_simvol = input('За кого вы будете играть?(X или O)\n')
        if choice_game == 1:
            print('Игра с другом выбрана')
            step_num = randint(1,2)
            if step_num == 1:
                print('Первым будет ходить X\n')
                game_step(step_num, place_game, count_for_place, setting_place, count_win)
            if step_num == 2:
                print('Первым будет ходить O\n')
                step_num = 0
                game_step(step_num, place_game, count_for_place, setting_place, count_win)
        if choice_game == 2:
            print('Выбрана игра с компьтером')
            step_num = randint(1,2)
            if step_num == 1:
                print('Первым будет ходить X\n')
                game_step_comp(step_num, place_game, count_for_place, setting_place, count_win, game_simvol)
            if step_num == 2:
                print('Первым будет ходить O\n')
                step_num = 0
                game_step_comp(step_num, place_game, count_for_place, setting_place, count_win, game_simvol)
    except ValueError:
        print('В данное поле буквы вписывать нельзя')
    

while (OK == 0):
    print('Добро пожаловать! Вы находитесь в игре крестики-нолики')
    choice = input('Хотите запустить новую игру?(Y/N)')
    if choice == 'Y':
        game(count_for_place, count_win)
        print_static_file(count_win_x, count_win_o, empthy_win, win_player, win_comp, static_for_game)
    else:
        OK = 1
