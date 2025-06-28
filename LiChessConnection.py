import berserk
import chess

API_TOKEN: str = r""
session = berserk.TokenSession(API_TOKEN)
client = berserk.Client(session=session)


#######################################
#  Main Functions to control the game
#######################################

# To start a new game, can enter game time and rating range of opponent
client.board.seek()

#to make a game
client.board.make_move()

# check turn
chess.Board.turn()