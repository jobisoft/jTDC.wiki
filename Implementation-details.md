# BRAM recorder

The central element of the jTDC is the BRAM recorder. Since most FPGA feature lots of on-chip-memory, called Block-RAM or BRAM, I choose to store all hit information (leading or trailing edge of the data inputs) directly in BRAM without doing any buffering or filtering.

 
