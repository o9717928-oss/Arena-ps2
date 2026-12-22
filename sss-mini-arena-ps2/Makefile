EE_BIN = SSS_Mini_Arena.elf
EE_OBJS = main.o
EE_LIBS = -lgskit -ldmakit -lpad -lkernel -lm
EE_INCS += -I$(PS2DEV)/gsKit/include
EE_CFLAGS += -O2 -G0 -Wall -Wextra
EE_TOOL_PREFIX = mips64r5900el-ps2-elf-

all: $(EE_BIN)

clean:
	rm -f $(EE_OBJS) $(EE_BIN)

include $(PS2SDK)/samples/Makefile.eeglobal
