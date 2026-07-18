from core.script_generator import generate_script
from utils.file_writer import save_script

deity = "Shiva"
topic = "introduction"

script = generate_script(deity, topic)

saved_file = save_script(deity, script)

print("\n========== GENERATED SCRIPT ==========\n")
print(script)

print("\n======================================")
print(f"Script saved to: {saved_file}")