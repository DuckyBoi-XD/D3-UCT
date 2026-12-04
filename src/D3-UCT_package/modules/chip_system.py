import pygame
import setting
import savefile
from pathlib import Path

class chip_function:
    def __int__(self):
        self.chipRadius = 40
        self.smallChipRadius = 20
        self.chipPos = [600, 350]
        self.chipCurrentPos = [600, 350]
        self.chipArcAngles = (270, 330, 30, 90, 150, 210)
        self.chipValues = ("1", "5", "10", "25", "100", "500", "1000", "5000", "25000", "100000")
        self.chipValuePositions = ((0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (8, 0), (9, 0))

        chipData1 = []
        chipData5 = []
        chipData10 = []
        chipData25 = []
        chipData100 = []
        chipData500 = []
        chipData1000 = []
        chipData5000 = []
        chipData25000 = []
        chipData100000 = []

        self.chipData = (chipData1, chipData5, chipData10, chipData25, chipData100, chipData500,
                            chipData1000, chipData5000, chipData25000, chipData100000)
        
        self.chipValueColours = (setting.white, setting.red_colour, setting.blue_colour, setting.green_colour, setting.black_colour, 
                                 setting.bright_purple_colour, setting.yellow_colour, setting.orange_colour, setting.dark_blue, setting.light_blue)
        
        self.chipDisplayPriority = []

        self.threeCharFont = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 40)
        self.fourCharFont = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 30)
        self.fiveCharFont = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 25)
        self.sixCharFont = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 23)

        self.threeCharFontSmall = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 16)
        self.fourCharFontSmall = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 13)
        self.fiveCharFontSmall = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 10)
        self.sixCharFontSmall = pygame.font.Font(Path(__file__).resolve().parent.parent / "assets"/ "fonts" / "chipText.ttf", 8)

        self.chipFontList = (self.threeCharFont, self.fourCharFont, self.fiveCharFont, self.sixCharFont)
        self.chipFontListSmall = (self.threeCharFontSmall, self.fourCharFontSmall, self.fiveCharFontSmall, self.sixCharFontSmall)

        self.chipExchangePosChords1 = []
        self.chipExchangePosChords2 = []
        self.chipExchangePosChordsOutline1 = []
        self.chipExchangePosChordsOutline2 = []

        self.chipExchange = []
        self.chipExchangeOn = False
        self.chipExchangehighlightOn = False
        self.chipExchangeHighlight = []

        self.chipExchangeValue1 = 0
        self.chipExchangeValue2 = 0
        self.chipExchangeStr1 = "0"
        self.chipExchangeStr2 = "0"
        self.exchangeChipSelection = 0

        self.chipSmallExchangeList = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
        self.chipSmallExchangeListtemp = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

        self.chipStartPositions = {}
        for index, i in enumerate(self.chipValues):
            startingx = index * 100 + (index+1)*(200/11) + 50
            self.chipStartPositions[i] = (startingx, 650)

        for index, i in enumerate(savefile.CHIPS):
            if i != 0:
                self.offset = 5
                self.offsetreal = 0
                self.sideOffset = 0
                for _ in range(0, i):
                    self.sideOffset = int(str(self.offset/350)[0]) * 5
                    self.offset = self.offset - int(str(self.offset/350)[0]) * 350
                    self.chipData[index].append({"value": self.chipValues[index],
                                                 "colour": self.chipValueColours[index],
                                                 "position": [((self.chipStartPositions)[self.chipValues[index]])[0] - self.sideOffset, ((self.chipStartPositions[self.chipValues[index]])[1] - self.offset)],
                                                 "override": False,
                                                 "outline": False,
                                                 "previous position": [],
                                                 "redo priority": None,
                                                })
                    self.offset += 10
                    self.offsetreal += 10

        for indexa, lista in enumerate(self.chipData):
            for indexb, _ in enumerate(lista):
                self.chipDisplayPriority.append((indexa, indexb))