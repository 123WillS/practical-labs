import os
ports = [f for f in os.listdir('/dev') if f.startswith('video')]
print(f"Camera detected by the system: {ports}")
