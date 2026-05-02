CC = gcc
CFLAGS = -Wall -Wextra -std=c11 -g
SRCDIR = src
OBJDIR = obj

SRCS = $(SRCDIR)/main.c $(SRCDIR)/fileio.c $(SRCDIR)/auth.c $(SRCDIR)/patient.c $(SRCDIR)/tech.c $(SRCDIR)/admin.c
OBJS = $(SRCS:$(SRCDIR)/%.c=$(OBJDIR)/%.o)
TARGET = medical_system

.PHONY: all clean run test seed data

all: $(TARGET)

$(OBJDIR):
	mkdir -p $(OBJDIR)

$(OBJDIR)/%.o: $(SRCDIR)/%.c $(SRCDIR)/structs.h | $(OBJDIR)
	$(CC) $(CFLAGS) -I$(SRCDIR) -c $< -o $@

$(TARGET): $(OBJS)
	$(CC) $(CFLAGS) -o $@ $^

run: $(TARGET)
	./$(TARGET)

clean:
	rm -rf $(OBJDIR) $(TARGET)

/* ========== Compile with ncurses TUI (bonus) ========== */
tui: CFLAGS += -DTUI_MODE -lncurses
tui: $(TARGET)

/* ========== Compile test harness ========== */
test: $(TARGET)
	@echo "Running tests..."
	@./test_harness.sh
	@echo "All tests passed (if exit 0)."

/* ========== Seed data ========== */
data:
	@mkdir -p data
	@echo "Seeding test data..."
	@python3 seed_data.py
	@echo "Data seeded."
