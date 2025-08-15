# Masala: 20
# Mahsulotlar omborini boshqarish

# def omborni_boshqarish(**piece):
#     umumiy_miqdor = 0
#     ombor = {}
#     kam_mahsulotlar = []
#
#     for mahsulot, miqdor in piece.items():
#         ombor[mahsulot] = miqdor
#         umumiy_miqdor += miqdor
#
#         if miqdor < 10:
#             kam_mahsulotlar.append(mahsulot)
#
#     hisobot = "OMBOR BOSHQARUV HISOBOTI\n"
#     hisobot += "=" * 35 + "\n"
#     hisobot += f"Hisobot sanasi: Bugun\n"
#     hisobot += f"Ombordagi mahsulot turlari: {len(ombor)}\n\n"
#     hisobot += "Mahsulotlar ro'yxati: \n"
#     hisobot += "-" * 35 + "\n"
#
#     for mahsulot, miqdor in piece.items():
#         mahsulot_nomi = mahsulot.replace("-", " ").title()
#
#         if miqdor < 5:
#             holat = "Juda kam!"
#         elif miqdor < 10:
#             holat = "Kam!"
#         elif miqdor < 50:
#             holat = "Yetarli!"
#         else:
#             holat = "Ko'p!"
#
#         hisobot += f"{mahsulot_nomi:<15}: {miqdor:>3} dona ({holat})\n"
#                                                              # \n - new line
#     hisobot += "-" * 35 + "\n"
#     hisobot += f"Umumiy miqdor: {umumiy_miqdor} dona!\n"
#
#     if kam_mahsulotlar:
#         hisobot += "\n Ogohlantirish: \n"
#         hisobot += "Quyidagi mahsulotlar kam qolgan: \n"
#
#         for mahsulot in kam_mahsulotlar:
#             hisobot += f" - {mahsulot.replace('_', ' ').title()}\n"
#
#     return hisobot
#
# ombor_holati = omborni_boshqarish(
#     olma=150,
#     nok=200,
#     kiwi=5,
#     anor=10,
#     shaptoli=30,
#     orik=25,
#     uzum=55,
#     anjir=2
# )
#
# print(ombor_holati)




# prices = {
#     'ACME': 45.23,
#     'AAPL': 612.78,
#     'IBM': 205.55,
#     'HPQ': 37.20,
#     'FB': 10.75
# }
#
# min_price = min(zip(prices.values(), prices.keys()))
#
# max_price = max(zip(prices.values(), prices.keys()))



# import random
#
# print("Men 1 dan 100 gacha bir son o‘yladim. Topishga harakat qiling!")
#
# son = random.randint(1, 100)
# urinishlar = 0
#
# while True:
#     taxmin = int(input("Sizning taxminingiz: "))
#     urinishlar += 1
#
#     if taxmin < son:
#         print("Men o‘ylagan son undan katta.")
#     elif taxmin > son:
#         print("Men o‘ylagan son undan kichik.")
#     else:
#         print(f"To‘g‘ri! Siz {urinishlar} ta urinishda topdingiz!")
#         break





# print("1 dan 100 gacha bir son o‘ylang. Men uni topishga harakat qilaman!")
#
# past = 1
# yuqori = 100
# urinish = 0
#
# while True:
#     urinish += 1
#     taxmin = (past + yuqori) // 2
#     print(f"Menimcha bu son: {taxmin}")
#
#     javob = input("Soningiz bundan (k)ichikmi, (b)alandmi, yoki (t)o‘g‘rimi? ").lower()
#
#     if javob == 't':
#         print(f"Yashang! Men {urinish} urinishda topdim.")
#         break
#     elif javob == 'k':
#         yuqori = taxmin - 1
#     elif javob == 'b':
#         past = taxmin + 1
#     else:
#         print("Iltimos, faqat 'k', 'b' yoki 't' deb javob bering.")




##ToshQaychQog'oz
# import random
#
# print("Rock, Paper, Scissors o‘yiniga xush kelibsiz!")
# print("Tanlang: rock, paper, yoki scissors")
#
# while True:
#     user = input("Sizning tanlovingiz: ").lower()
#     options = ['rock', 'paper', 'scissors']
#
#     if user not in options:
#         print("Noto‘g‘ri tanlov. Iltimos, 'rock', 'paper', yoki 'scissors' deb yozing.")
#         continue
#
#     computer = random.choice(options)
#     print(f"Kompyuter tanladi: {computer}")
#
#     if user == computer:
#         print("Durang!")
#     elif (
#             (user == "rock" and computer == "scissors") or
#             (user == "scissors" and computer == "paper") or
#             (user == "paper" and computer == "rock")
#     ):
#         print("Siz yutdingiz! 🎉")
#     else:
#         print("Kompyuter yutdi! 😢")
#
#     yana = input("Yana o‘ynaysizmi? (ha/yo‘q): ").lower()
#     if yana != 'ha':
#         print("O‘yin tugadi. Rahmat!")
#         break




##TicTac Toe
# def print_board(board):
#     for row in board:
#         print(" | ".join(row))
#         print("-" * 5)
#
# def check_win(board, player):
#     # Gorizontal yoki vertikal yoki diagonal
#     for i in range(3):
#         if all([cell == player for cell in board[i]]):  # qator
#             return True
#         if all([board[j][i] == player for j in range(3)]):  # ustun
#             return True
#     if all([board[i][i] == player for i in range(3)]):  # diagonal
#         return True
#     if all([board[i][2 - i] == player for i in range(3)]):  # diagonal
#         return True
#     return False
#
# def is_draw(board):
#     return all([cell in ['X', 'O'] for row in board for cell in row])
#
# # Boshlanishi
# board = [["1", "2", "3"],
#          ["4", "5", "6"],
#          ["7", "8", "9"]]
#
# current_player = "X"
#
# while True:
#     print_board(board)
#     move = input(f"{current_player} o‘yinchi, tanlang (1-9): ")
#
#     # Joylashuvni hisoblash
#     if not move.isdigit() or int(move) < 1 or int(move) > 9:
#         print("Xato. 1-9 orasida son kiriting.")
#         continue
#
#     row = (int(move)-1) // 3
#     col = (int(move)-1) % 3
#
#     if board[row][col] in ['X', 'O']:
#         print("Bu joy band. Boshqa tanlang.")
#         continue
#
#     board[row][col] = current_player
#
#     if check_win(board, current_player):
#         print_board(board)
#         print(f"{current_player} g‘olib! 🎉")
#         break
#
#     if is_draw(board):
#         print_board(board)
#         print("Durang! 😐")
#         break
#
#     current_player = "O" if current_player == "X" else "X"




##TicTac Toe2
# import random
#
# def print_board(board):
#     for row in board:
#         print(" | ".join(row))
#         print("-" * 5)
#
# def check_win(board, player):
#     for i in range(3):
#         if all([cell == player for cell in board[i]]):
#             return True
#         if all([board[j][i] == player for j in range(3)]):
#             return True
#     if all([board[i][i] == player for i in range(3)]) or \
#        all([board[i][2 - i] == player for i in range(3)]):
#         return True
#     return False
#
# def get_available_moves(board):
#     moves = []
#     for i in range(3):
#         for j in range(3):
#             if board[i][j] not in ['X', 'O']:
#                 moves.append((i, j))
#     return moves
#
# def ai_move(board):
#     return random.choice(get_available_moves(board))
#
# board = [["1", "2", "3"],
#          ["4", "5", "6"],
#          ["7", "8", "9"]]
#
# while True:
#     print_board(board)
#     move = input("Siz (X), joy tanlang (1-9): ")
#
#     if not move.isdigit() or int(move) < 1 or int(move) > 9:
#         print("Xato tanlov.")
#         continue
#
#     row = (int(move)-1) // 3
#     col = (int(move)-1) % 3
#
#     if board[row][col] in ['X', 'O']:
#         print("Bu joy band.")
#         continue
#
#     board[row][col] = "X"
#
#     if check_win(board, "X"):
#         print_board(board)
#         print("Siz yutdingiz! 🎉")
#         break
#
#     if len(get_available_moves(board)) == 0:
#         print_board(board)
#         print("Durang!")
#         break
#
#     # Kompyuter navbati
#     ai_r, ai_c = ai_move(board)
#     board[ai_r][ai_c] = "O"
#     print(f"Kompyuter ({ai_r*3+ai_c+1}) joy tanladi.")
#
#     if check_win(board, "O"):
#         print_board(board)
#         print("Kompyuter yutdi! 😢")
#         break
#
#     if len(get_available_moves(board)) == 0:
#         print_board(board)
#         print("Durang!")
#         break






#
# import pygame
# import random
#
# # Pygame-ni ishga tushirish
# pygame.init()
#
# # O'yin oynasi o'lchami
# width = 600
# height = 400
# screen = pygame.display.set_mode((width, height))
# pygame.display.set_caption("🐍 Snake Game")
#
# # Ranglar
# black = (0, 0, 0)
# green = (0, 255, 0)
# red = (255, 0, 0)
# white = (255, 255, 255)
#
# # Ilon bloki va tezlik
# snake_block = 20
# snake_speed = 15
#
# # Sozlamalar
# clock = pygame.time.Clock()
# font = pygame.font.SysFont("arial", 25)
#
# def draw_snake(snake_list):
#     for x in snake_list:
#         pygame.draw.rect(screen, green, [x[0], x[1], snake_block, snake_block])
#
# def draw_message(msg, color, y_offset=0):
#     mesg = font.render(msg, True, color)
#     screen.blit(mesg, [width / 6, height / 3 + y_offset])
#
# def game_loop():
#     game_over = False
#     game_close = False
#
#     # Ilon boshlang'ich joyi
#     x = width // 2
#     y = height // 2
#     dx = 0
#     dy = 0
#
#     snake_list = []
#     length = 1
#
#     # Ovqat joyi
#     food_x = random.randrange(0, width - snake_block, snake_block)
#     food_y = random.randrange(0, height - snake_block, snake_block)
#
#     while not game_over:
#
#         while game_close:
#             screen.fill(black)
#             draw_message("Yutqazdingiz! Qayta o'ynash uchun C, chiqish uchun Q bosing.", red)
#             pygame.display.update()
#
#             for event in pygame.event.get():
#                 if event.type == pygame.KEYDOWN:
#                     if event.key == pygame.K_q:
#                         game_over = True
#                         game_close = False
#                     elif event.key == pygame.K_c:
#                         return game_loop()
#
#         for event in pygame.event.get():
#             if event.type == pygame.QUIT:
#                 game_over = True
#             elif event.type == pygame.KEYDOWN:
#                 if event.key == pygame.K_LEFT and dx == 0:
#                     dx = -snake_block
#                     dy = 0
#                 elif event.key == pygame.K_RIGHT and dx == 0:
#                     dx = snake_block
#                     dy = 0
#                 elif event.key == pygame.K_UP and dy == 0:
#                     dy = -snake_block
#                     dx = 0
#                 elif event.key == pygame.K_DOWN and dy == 0:
#                     dy = snake_block
#                     dx = 0
#
#         x += dx
#         y += dy
#
#         # Chegaraga urilsa
#         if x < 0 or x >= width or y < 0 or y >= height:
#             game_close = True
#
#         screen.fill(black)
#         pygame.draw.rect(screen, red, [food_x, food_y, snake_block, snake_block])
#
#         snake_head = [x, y]
#         snake_list.append(snake_head)
#
#         if len(snake_list) > length:
#             del snake_list[0]
#
#         # O'ziga urilsa
#         for segment in snake_list[:-1]:
#             if segment == snake_head:
#                 game_close = True
#
#         draw_snake(snake_list)
#         pygame.display.update()
#
#         # Ovqat yeyilsa
#         if x == food_x and y == food_y:
#             food_x = random.randrange(0, width - snake_block, snake_block)
#             food_y = random.randrange(0, height - snake_block, snake_block)
#             length += 1
#
#         clock.tick(snake_speed)
#
#     pygame.quit()
#     quit()
#
# # O'yinni boshlash
# game_loop()
