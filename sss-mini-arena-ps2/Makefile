EE_BIN = SSS_Mini_Arena.elf
EE_OBJS = main.o
EE_LIBS = -lgskit -ldmakit -lpad -lkernel -lm
EE_INCS += -I$(PS2DEV)/gsKit/include
EE_CFLAGS += -O2 -G0 -Wall -Wextra

# Explicit PS2SDK toolchain commands for the ps2dev container.
EE_CC = mips64r5900el-ps2-elf-gcc
EE_CXX = mips64r5900el-ps2-elf-g++
EE_AS = mips64r5900el-ps2-elf-as
EE_AR = mips64r5900el-ps2-elf-ar
EE_STRIP = mips64r5900el-ps2-elf-strip

all: $(EE_BIN)

clean:
	rm -f $(EE_OBJS) $(EE_BIN)

include $(PS2SDK)/samples/Makefile.eeglobal
