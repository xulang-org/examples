TARGET ?= xtensa-esp32-none
PORT ?= /dev/cu.usbserial-2110
BAUD ?= 115200

XU ?= ../../bin/xu
IMAGE_TOOL ?= ../../scripts/esp32_image.py
ESPTOOL ?= /Users/dmy/.espressif/python_env/idf5.0_py3.12_env/bin/esptool.py

BUILD_DIR ?= build
ELF = $(BUILD_DIR)/esp32_ui.elf
BIN = $(BUILD_DIR)/esp32_ui.bin

.PHONY: all build pack flash monitor clean

all: build pack

build: $(ELF)

$(ELF): main.xu
	@mkdir -p $(BUILD_DIR)
	XU_ROOT=$(abspath ../..) XU_STDLIB_ROOT=$(abspath ../../src) XUPATH="" XU_WIDTH32=warn $(XU) build main.xu --target $(TARGET) -o $(ELF)

pack: $(BIN)

$(BIN): $(ELF)
	python3 $(IMAGE_TOOL) pack $(ELF) $(BIN)

flash: $(BIN)
	$(ESPTOOL) --port $(PORT) write_flash 0x10000 $(BIN)

monitor:
	python3 -m serial.tools.miniterm $(PORT) $(BAUD)

clean:
	rm -rf $(BUILD_DIR)
