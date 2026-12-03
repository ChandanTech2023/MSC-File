'''Short-term memory has a limited capacity. The average person can remember 7 ± 2 digits. This was established in experiments by Miller 
1. Write a Python simulation that models:
Miller’s Law 7±2 (often referred to as the “magic number seven,” that highlights how the human brain can comfortably process around seven (±2) pieces of information at once.): STM can hold roughly 5–9 chunks.
Short Term Memory (STM) decay: unrehearsed information loses strength over time.
Rehearsal: repeating an item refreshes its STM strength.
Transfer to LTM: sufficiently rehearsed information moves to long-term memory.'''
import time
class MemorySystem:
    def __init__(self, capacity=7):
        # Validate Miller's Law capacity range (5 to 9 chunks)
        if not (5 <= capacity <= 9):
            raise ValueError("Miller's Law capacity must be between 5 and 9 chunks.")
        
        self.capacity = capacity          # Max chunks STM can hold (default 7)
        self.stm = {}                     # Format: {chunk: {"strength": int, "rehearsals": int}}
        self.ltm = []                     # List of chunks transferred to Long-Term Memory
        self.initial_strength = 3         # Starting strength of a new item in STM
        self.ltm_threshold = 3            # Rehearsals required to transfer to LTM

    def apply_decay(self):
        """Reduces strength of all items in STM by 1 per time step."""
        forgotten = []
        for chunk in self.stm:
            self.stm[chunk]["strength"] -= 1
            if self.stm[chunk]["strength"] <= 0:
                forgotten.append(chunk)
        
        # Remove items whose strength dropped to 0
        for chunk in forgotten:
            del self.stm[chunk]
            print(f"  [DECAY] '{chunk}' decayed completely and was forgotten.")

    def process_input(self, chunk):
        """Processes incoming information: decays old items, rehearses, or adds new chunk."""
        print(f"\n--- Input Chunk: '{chunk}' ---")
        
        # Step 1: Time passes, apply STM decay to existing items
        self.apply_decay()

        # Step 2: Check if item is already in LTM
        if chunk in self.ltm:
            print(f"  [LTM] '{chunk}' is already stored in Long-Term Memory.")
            return

        # Step 3: Rehearsal if item is already in STM
        if chunk in self.stm:
            self.stm[chunk]["strength"] = self.initial_strength  # Refresh strength
            self.stm[chunk]["rehearsals"] += 1                   # Increment rehearsal count
            print(f"  [REHEARSAL] '{chunk}' repeated! Strength refreshed to {self.initial_strength}. "
                  f"(Rehearsals: {self.stm[chunk]['rehearsals']}/{self.ltm_threshold})")

            # Step 4: Transfer to LTM if sufficiently rehearsed
            if self.stm[chunk]["rehearsals"] >= self.ltm_threshold:
                del self.stm[chunk]
                self.ltm.append(chunk)
                print(f"  [TRANSFER -> LTM] '{chunk}' moved to Long-Term Memory!")
        
        # Step 5: New item enters STM
        else:
            # Enforce Miller's Law capacity limit (5-9)
            if len(self.stm) >= self.capacity:
                # Find and drop the item with the lowest strength
                weakest_chunk = min(self.stm, key=lambda k: self.stm[k]["strength"])
                del self.stm[weakest_chunk]
                print(f"  [CAPACITY FULL ({self.capacity})] Dropped '{weakest_chunk}' to make space.")

            self.stm[chunk] = {"strength": self.initial_strength, "rehearsals": 1}
            print(f"  [ADDED TO STM] '{chunk}' entered STM (Strength: {self.initial_strength}).")

    def show_status(self):
        """Displays current state of STM and LTM."""
        stm_view = {k: f"Str:{v['strength']}, Reh:{v['rehearsals']}" for k, v in self.stm.items()}
        print(f"  Current STM ({len(self.stm)}/{self.capacity}): {stm_view}")
        print(f"  Current LTM: {self.ltm}")


# --- Simulation Execution ---
if __name__ == "__main__":
    # Initialize STM with capacity = 5 (within 7 +/- 2 range) to clearly demonstrate overflow
    brain = MemorySystem(capacity=5)

    # Sequence of information chunks (includes repetitions for rehearsal and new items for decay/overflow)
    input_stream = [
        "Chunk_A", "Chunk_B", "Chunk_A", "Chunk_C", 
        "Chunk_A",  # Chunk_A reaches 3 rehearsals -> transfers to LTM
        "Chunk_D", "Chunk_E", "Chunk_F", "Chunk_G", "Chunk_H" # Triggers decay and capacity limit
    ]

    for item in input_stream:
        brain.process_input(item)
        brain.show_status()