""

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../")))
from backend.config import *

# Optional library for colorizing menus
from colorama import just_fix_windows_console, Fore as F, Back as B, Style as S, Cursor as C
import textwrap

if os_name == 'nt':
    from msvcrt import getch

just_fix_windows_console()

class Borders:
    H = "─"
    V = "│"
    TL = "┌"
    TR = "┐"
    BL = "└"
    BR = "┘"

    class Fills:
        L = "▐"
        R = "▌"
        T = "▄"
        B = "▀"
        TL = "▗"
        TR = "▖"
        BR = "▘"
        BL = "▝"
        F = "█"
        
    class Junction:
        T = "┬"
        L = "├"
        B = "┴"
        R = "┤"
        X = "┼"

dimpipe = S.DIM + Borders.V + S.RESET_ALL

#======== CLEAR SCREEN =======================================================#
def clear_screen():
    """
    Clear the Screen
    """
    os.system('cls' if (os_name == 'nt') else 'clear')
#=============================================================================#


#======== PAUSE FOR INPUT ====================================================#
def pause():
    if os_name == 'posix':
            os.system("sh -c 'read -n 1'")
    else:
        getch()
#=============================================================================#


class MenuPrinter:
    
    #======== INITIALIZE =====================================================#
    def __init__(self, width: int = 50, padding: int = 2):
        """
        Create a new MenuPrinter to programatically print menus.

        Args:
            width (int): The width of the menu. Actual width of the region of
                printable text is `width - (2 * padding) - 2`.
            padding (int) : The amount of characters to pad the sides with.            
        """
        self.width = width
        '''
        The width of the menu. Actual width of the region of        
        printable text is `width - (2 * padding) - 2`.
        '''
        self.padding = padding
        '''
        The amount of characters to pad the sides with. 
        '''
        self.__buffer = ""
        '''
        The buffer containing messages to store.
        '''
    #=========================================================================#


    #======== ADD TO BUFFER ==================================================#
    def buffer(self, msg: str):
        """
        Buffer a message to be printed after the menu is finished printing

        Args:
            msg (str): The message to be printed.
        """
        self.__buffer += msg + "\n"
    #=========================================================================#
    

    #======== FLUSH BUFFER ===================================================#
    def flush(self):
        """
        Print the contents of the buffer and reset it.
        """
        print(self.__buffer, end="")
        self.__buffer = ""
    #=========================================================================#
    

    #======== INSERT PADDING =================================================#
    def pad(self, padding: int=None, fillchar: chr=" "):
        """
        Print padding of a certain character and ammount of spaces
        
        Args:
            padding (int): The number of characters to pad. Defaults to 
             `this.padding`
            fillchar (chr): The character to repeat. Default is ' '.
        """
        # Multiplying a string by an int will repeat the string that many times
        return fillchar * (padding if padding is not None else self.padding)
    #=========================================================================#
    

    #======== PRINT MENU LINE ================================================#
    def __mprintln(self, contents: str):
        print(f"{dimpipe}{self.pad()}{contents}{self.pad()}{dimpipe}")
    #=========================================================================#


    #======== PRINT BOTTOM ===================================================#
    def __botprint(self, width: int):
        print(
            S.DIM + 
            Borders.BL + 
            (Borders.H * (width - 2)) +
            Borders.BR + 
            S.RESET_ALL
        )
    #=========================================================================#


    #======== CONTINUE PRINT =================================================#
    def __contPrint(self, width: int):
        print(
            C.UP() +
            S.DIM +
            Borders.Junction.L +
            C.FORWARD(width-2) +
            Borders.Junction.R +
            S.RESET_ALL
        )
    #=========================================================================#


    #======== PRINT MENU =====================================================#
    def printMenu(
        self,
        header: str,
        *options: str,
        in_padding: int = None,
        in_width: int = None,
        flush_buffer: bool = True,
        starting_num: int = 1,
        back_footer: bool = False,
        back_label: str = "← BACK",
        clear: bool = True,
        centered: bool = False
    ):
        """
        Print a programatically formatted menu, optionally with buffer flush
        and numbered options.

        Args:
            header (str): The header of this menu.
            options (tuple[str,...]): Any number of menu options.
            in_padding (int): Override the padding of the base class. Defaults
             to `None` which sets it to the default.
            in_width (int): Override the width of the base class. Defaults
             to `None` which sets it to the default.
            flush_buffer (bool): Whether or not to output the buffer and clear
             it. Defaults to True.
            starting_num (int): What value to start numbering at. Defaults to 
             1. Setting it to None removes the numbering altogether.
            clear (bool): When True, the screen is cleared before drawing the 
             menu. Default is True.
        """
        padding = self.padding if (in_padding == None) else in_padding
        width = self.width if (in_width == None) else in_width 
        contentwidth = width - (2 * padding) - 2
        counter = starting_num if not centered else None

        #if clear:
        #    clear_screen()

        #-------- PRINT HEADER -----------------------------------------------#
        if header is not None:
            # Print the top of the header
            print(f"{S.DIM}{Borders.TL}{Borders.H * (width - 2)}{Borders.TR}{S.RESET_ALL}")
        
            # Wrap title text
            headerLines = textwrap.wrap(header, contentwidth)

            # Print the title
            for line in headerLines:
                self.__mprintln(S.BRIGHT + line.center(contentwidth) + 
                                S.RESET_ALL)
        #---------------------------------------------------------------------#
        
        self.__botprint(width)

        # Define a column specifically for numbers. We get the biggest 
        # number, as it will be the widest. Include the dot at the end.
        numcolwidth = len(str(len(options)+1)+".")
        textcolwidth = contentwidth - numcolwidth - 1

        if len(options) >= 1:
            print(C.UP() + S.DIM + Borders.Junction.L + C.FORWARD(width-2) + Borders.Junction.R + S.RESET_ALL)
            #-------- PRINT OPTIONS ------------------------------------------#
            for row in options:
                rowLines = textwrap.wrap(row, contentwidth if counter==None 
                                         else textcolwidth)

                #-------- NUMBERING DISABLED ---------------------------------#
                if counter == None:
                    for line in rowLines:
                        self.__mprintln(line.ljust(contentwidth) if not centered else line.center(contentwidth))
                #-------- NUMBERING ENABLED ----------------------------------#
                else:
                    # Print the first line of this row with its number
                    self.__mprintln("%s %s"%(
                        f"{counter}.".rjust(numcolwidth), 
                        rowLines[0].ljust(textcolwidth)))

                    # Print any remaining lines of this row 
                    for line in rowLines[1:]:
                        self.__mprintln("%s %s"%(
                            " " * numcolwidth,
                            line.ljust(textcolwidth)))

                    # Increment the counter
                    counter += 1
                #-------------------------------------------------------------#
            #-----------------------------------------------------------------#

            # Print the end
            self.__botprint(width)
        #---------------------------------------------------------------------#

        if back_footer:
            self.__contPrint(width)
            if counter == None:
                footerLines = textwrap.wrap(back_label, contentwidth)

                for line in footerLines:
                    self.__mprintln(f"{S.BRIGHT}{line.ljust(contentwidth)}{S.RESET_ALL}")
            else:
                footerLines = textwrap.wrap(back_label, textcolwidth)

                self.__mprintln(
                    S.BRIGHT +
                    "%s %s"%(
                        "0.".rjust(numcolwidth),
                        footerLines[0].ljust(textcolwidth)
                    ) +
                    S.RESET_ALL
                )
                
                for line in footerLines[1:]:
                    self.__mprintln(
                        S.BRIGHT + 
                        "%s %s"%(
                            "".rjust(numcolwidth),
                            line.ljust(textcolwidth)
                        ),
                        S.RESET_ALL
                    )
            self.__botprint(width)

        # Print a blank line
        print()

        #-------- FLUSH BUFFER -----------------------------------------------#
        # If the buffer is to be flushed, flush it here
        if flush_buffer:
            self.flush()
            print()
        #---------------------------------------------------------------------#
    #=========================================================================#
