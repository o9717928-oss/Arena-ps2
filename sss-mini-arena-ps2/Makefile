PS2_GCC = $(PS2DEV)/ee/bin/mips64r5900el-ps2-elf-gcc
PS2SDK_EE_LIB = $(PS2SDK)/ee/lib
GSKIT_LIB = $(GSKIT)/lib
INCLUDES = -I$(PS2SDK)/ee/include -I$(PS2SDK)/common/include -I$(GSKIT)/include -I.

CFLAGS = -D_EE -G0 -O2 -Wall -Wextra $(INCLUDES)
LDFLAGS = -T$(PS2SDK)/ee/startup/linkfile -Wl,-zmax-page-size=128 -L$(PS2SDK_EE_LIB) -L$(GSKIT_LIB)
LIBS = -lgskit -ldmakit -lpad -lkernel -lm

all: SSS_Mini_Arena.elf

main.o: main.c
	$(PS2_GCC) $(CFLAGS) -c $< -o $@

SSS_Mini_Arena.elf: main.o
	$(PS2_GCC) $(LDFLAGS) -o $@ $< $(LIBS)

clean:
	rm -f main.o SSS_Mini_Arena.elf

.PHONY: all clean
