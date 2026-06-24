#Canillas, Sebastian Wolfgang A. :D
#References: w3schools.com, geeksforgeeks.org
maindeck = []
deckdict = {'2-':2,'3-':3,'4-':4,'5-':5,'6-':6,'7-':7,'8-':8,'9-':9,'10':10,'J-':10,'Q-':10,'K-':10,'A-':11}
class Player:
    def __init__ (self, name = 'default', money = 89000):
        self.name = name
        self.money = money
        self.strategy = defaultstrategy()
        
    def hit(self):
        global player
        dealerr = dealer.split(',')
        player = player + ',' + currentgame.cardlist[0] #adds cards
        currentgame.cardlist.pop(0) #removes the card from deck
        playerscore = score(player)
        print(f'Dealer: {dealerr[0]},?-?')
        print(f'Player: {player}')
        if playerscore > 21:
            return self.stand()
        else: return currentgame.blackjackmenu2()
        
    def automatedhit(self):
        global player
        dealerr = dealer.split(',')
        player = player + ',' + currentgame.cardlist[0] #adds cards
        currentgame.cardlist.pop(0) #removes the card from deck
        playerscore = score(player)
        print(f'Dealer: {dealerr[0]},?-?')
        print(f'Player: {player}')
        if playerscore > 21:
            return self.stand()
        else: return currentgame.automatedblackjackmenu2(defaultstrategy())
        
    def doubledown(self):
        global player
        dealerr = dealer.split(',')
        player = player + ',' + currentgame.cardlist[0] #adds cards
        currentgame.cardlist.pop(0) #removes the card from deck
        playerscore = score(player)
        print(f'Dealer: {dealerr[0]},?-?')
        print(f'Player: {player}')
        self.stand('3')
        
    def stand(self, choice ='2'):
        global dealer
        global player
        dealerscore = score(dealer)
        playerscore = score(player)
        if playerscore <= 21:
            while dealerscore < 17:
                dealer = dealer + ',' + currentgame.cardlist[0] #adds cards
                currentgame.cardlist.pop(0) #removes the card from deck
                dealerscore = score(dealer)
        scoring(choice)
        
    def checkodds(self):
        remainingcards = []
        totalcards = len(currentgame.cardlist)
        for card in currentgame.cardlist:
            if deckdict[str(card)[:2]] + score(player) <= 21:
                remainingcards.append(card)
            elif str(card)[:2] == 'A-':
                if score(player) < 21:
                  remainingcards.append(card)
        validcards = len(remainingcards)
        print(f'Odds that hand value will still be 21 or below: {validcards}/{totalcards}')
        return currentgame.otherblackjackmenu()
 
class Game:
    def __init__(self, gamename = 'defaultgame', numdecks = 8, standardbet = 10):
        self.gamename = gamename
        self.numdecks = numdecks
        self.bet = standardbet
        self.suits = ['C','D','H','S']
        self.values = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
        self.cardlist = []
        for cards in maindeck:
            self.cardlist.append(cards)
            
    def blackjackmenu(self):
        dealerr = dealer.split(',')
        print(f'Dealer: {dealerr[0]},?-?')
        print(f'Player: {player}')           
        self.cardlist.pop(0)
        self.cardlist.pop(0)
        self.cardlist.pop(0)
        self.cardlist.pop(0)
        self.otherblackjackmenu()
        
    def otherblackjackmenu(self):
        print("1 Hit\n2 Stand\n3 Double down\n4 Surrender\n5 Check odds")
        choice = input()
        if choice == '1':
            print('Hit')
            currentplayer.hit()
        elif choice == '2':
            print('Stand')
            currentplayer.stand()
        elif choice == '3':
            print('Double Down')
            currentplayer.doubledown()
        elif choice == '4':
            print('Surrender')
            scoring(choice)
        elif choice == '5':
            currentplayer.checkodds()
            
    def blackjackmenu2(self):
        print("1 Hit\n2 Stand")
        global player
        playerscore = 0
        while True:
            choice = input()
            playertotal = player.split(',')
            for i in playertotal:   
                playerscore += deckdict[str(i)[:2]]
            if choice == '1':
                print('Hit')
                currentplayer.hit()
            elif choice == '2':
                print('Stand')
                currentplayer.stand()
                break
    
    def automatedblackjackmenu(self, wohoi):
        dealerr = dealer.split(',')
        print(f'Dealer: {dealerr[0]},?-?')
        print(f'Player: {player}')           
        self.cardlist.pop(0)
        self.cardlist.pop(0)
        self.cardlist.pop(0)
        self.cardlist.pop(0)
        self.automatedotherblackjackmenu(wohoi)
        
    def automatedotherblackjackmenu(self, wohoi):
        print("1 Hit\n2 Stand\n3 Double down\n4 Surrender\n5 Check odds")
        if wohoi == '1':
            print('Hit')
            currentplayer.automatedhit()
        elif wohoi == '2':
            print('Stand')
            currentplayer.stand()
        elif wohoi == '3':
            print('Double Down')
            currentplayer.doubledown()
        elif wohoi == '4':
            print('Surrender')
            scoring(wohoi)
        elif wohoi == '5':
            currentplayer.checkodds()
            
    def automatedblackjackmenu2(self,wohoi):
        print("1 Hit\n2 Stand")
        global player
        playerscore = 0
        while playerscore < 22:
            playertotal = player.split(',')
            for i in playertotal:   
                playerscore += deckdict[str(i)[:2]]
            if wohoi == '1':
                print('Hit')
                currentplayer.automatedhit()
            elif wohoi == '2':
                print('Stand')
                currentplayer.stand()
                break
            
    def automatedgame(self):
        wohoi = defaultstrategy()
        self.automatedblackjackmenu(wohoi)
    
def defaultstrategy():
        dealerr = dealer.split(',')
        faceup = str(dealerr[0])[:2]
        faceuptotal = score(faceup)
        if faceuptotal == 11:
            if score(player) >=18: #S
                return '2'
            elif score(player) == 17: #US
                try: return '4'
                except: return '2'
            elif score(player) in [15,16]: #UH
                try: return '4'
                except: return '2'
            elif score(player) in [14,13,12]: #H
                return '1'
            elif score(player) == 11: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=10: #H
                return '1'
                
        elif faceuptotal == 10:
            if score(player) >=17: #S
                return '2' 
            elif score(player) in [15,16]: #UH
                try: return '4'
                except: return '2'
            elif score(player) in [14,13,12]: #H
                return '1'
            elif score(player) == 11: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=10: #H
                return '1'
                
        elif faceuptotal == 9:
            if score(player) >=17: #S
                return '2'
            elif score(player) == 16: #UH
                try: return '4'
                except: return '2'
            elif score(player) in [15,14,13,12]: #H
                return '1'
            elif score(player) in [11,10]: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=9: #H
                return '1'
                
        elif faceuptotal in [8,7]:
            if score(player) >=17: #S
                return '2'
            elif score(player) in [16,15,14,13,12]: #H
                return '1'
            elif score(player) in [11,10]: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=9: #H
                return '1'
            
        elif faceuptotal in [6,4,5]:
            if score(player) >=12: #S
                return '2'
            elif score(player) in [11,10,9]: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=8: #H
                return '1'
                
        elif faceuptotal == 3:
            if score(player) >=13: #S
                return '2'
            elif score(player) == 12: #H
                return '1'
            elif score(player) in [11,10,9]: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=8: #H
                return '1'
            
        elif faceuptotal == 2:
            if score(player) >=13: #S
                return '2' 
            elif score(player) == 12: #H
                return '1'
            elif score(player) in [11,10]: #DH
                try: return '3'
                except: return '1'
            elif score(player) <=9: #H
                return '1'
        
def scoring(choice):
    global dealer
    global player
    dealerscore = score(dealer)
    playerscore = score(player)
    if playerscore == dealerscore:
        print('Final Cards')
        print(f'Dealer: {dealer}\nDealer sum: {dealerscore}')
        print(f'Player: {player}\nPlayer sum: {playerscore}')
        print(f'Tie\nNo effect on money')
    elif choice == '4':
        currentplayer.money = int(currentplayer.money - (currentgame.bet/2))
        print('Final Cards')
        print(f'Dealer: {dealer}\nDealer sum: {dealerscore}')
        print(f'Player: {player}\nPlayer sum: {playerscore}')
        print(f'House wins\n{int(currentplayer.money + currentgame.bet/2)}\n{currentplayer.money}')
    else:
        if choice == '3':
            bet = int(currentgame.bet*2)
        elif choice == '2':
            bet = int(currentgame.bet)
        if playerscore > 21:
            result = 'Bust\n'
            winner = 'House'
            currentplayer.money = currentplayer.money - bet
            initialmoney = currentplayer.money + bet
        elif dealerscore > 21:
            result = ''
            winner = 'Player'
            currentplayer.money = currentplayer.money + bet
            initialmoney = currentplayer.money - bet
        elif playerscore > dealerscore:
            result = ''
            winner = 'Player'
            currentplayer.money = currentplayer.money + bet
            initialmoney = currentplayer.money - bet
        else:
            result = ''
            winner = 'House'
            currentplayer.money = currentplayer.money - bet
            initialmoney = currentplayer.money + bet
        print(f'{result}Final Cards') 
        print(f'Dealer: {dealer}\nDealer sum: {dealerscore}')
        print(f'Player: {player}\nPlayer sum: {playerscore}')
        print(f'{winner} wins\n{initialmoney}\n{currentplayer.money}')
        
def score(hand):
    cards = hand.split(',')
    total = 0
    aces = 0
    # Sum card values and count Aces
    for card in cards:
        value = str(card)[:2]
        if value == 'A-':
            aces += 1
        else:
            total += deckdict[value]

    # Treat Aces as 11 initially, then adjust if necessary
    total += aces * 11
    while total > 21 and aces > 0:
        total -= 10  # Convert one Ace from 11 to 1
        aces -= 1
    return int(total)

def makeaplayer(name='default', money=89000):
    players[name] = Player(name, money)

def chooseaplayer(): 
    for index, player in enumerate(sorted(players.values(), key=lambda p: p.name), 1):
            print(f"{index} {player.name} {player.money}")
    choice = int(input())   
    currentplayer = sorted(players.values(), key=lambda p: p.name)[choice - 1]
    return currentplayer
        
def initializegame(gamename='defaultgame', numdecks=8, standardbet=10):
    games[gamename] = Game(gamename, numdecks, standardbet)

def chooseagame(): 
    for index, game in enumerate(sorted(games.values(), key=lambda g: g.gamename), 1):
            print(f"{index} {game.gamename} {game.bet}")
    choice = int(input())
    currentgame = sorted(games.values(), key=lambda g: g.gamename)[choice - 1]
    return currentgame

def initialcards(cards): #cards inputed become cards for game
    splitcards = cards.split(',')
    for card in splitcards:
        maindeck.append(card)

initialcards(input())    
currentgame = Game()
dealer = currentgame.cardlist[0] + ',' + currentgame.cardlist[2]
player = currentgame.cardlist[1] + ',' + currentgame.cardlist[3]
currentplayer = Player()
players = {'default': Player()}
games = {'defaultgame': Game()}
while True:
    print("1 Make a player\n2 Choose a player\n3 Initialize a game\n4 Choose a game\n5 Play a game\n6 Play automated\n7 Exit")
    choice = input()
    if choice == "1":
        stat = input()
        stats = stat.split(',')
        name = stats[0] if stats[0] !='' else Player().name # sets the name to 'default' if no name is given
        money = int(stats[1]) if len(stats) > 1 else Player().money # sets the money to 89000 if no money is given
        makeaplayer(name, money)
    elif choice == "2":
        currentplayer = chooseaplayer()
    elif choice == "3":
        gamestat = input()
        gamestats = gamestat.split(',')
        gamename = gamestats[0] if gamestats[0] != '' else Game().gamename
        numdecks = int(gamestats[1]) if len(gamestats) > 1 else Game().numdecks
        standardbet = int(gamestats[2]) if len(gamestats) > 2 else Game().bet
        initializegame(gamename, numdecks, standardbet)
    elif choice == "4":
        currentgame = chooseagame()
    elif choice == "5":
        currentgame.blackjackmenu()
    elif choice == "6":
        currentgame.automatedgame()
    elif choice == "7":
        break
    try:
        dealer = currentgame.cardlist[0] + ',' + currentgame.cardlist[2]
        player = currentgame.cardlist[1] + ',' + currentgame.cardlist[3]
    except: None