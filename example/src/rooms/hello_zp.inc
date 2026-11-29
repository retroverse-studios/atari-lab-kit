; Hello's variables.
HST     ds 1                    ; 0 the help page, 1 the room
HDIRTY  ds 1                    ; help: half lines drawn. Room: 1 when the count needs drawing
HX      ds 1                    ; the cursor
HY      ds 1
HCLR    ds 1                    ; columns of the picture still to clear
HDOTS   ds 1                    ; dots left, 0-99, in decimal (BCD)
HNUM    ds 2                    ; the count as characters
