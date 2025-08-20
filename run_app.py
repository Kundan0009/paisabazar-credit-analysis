import subprocess
import sys
import os

print("🚀 Starting Paisabazaar Credit Score Predictor...")
print("📊 Training model and starting web server...")

try:
    # Run the Flask app
    subprocess.run([sys.executable, "app.py"], cwd=os.getcwd())
except KeyboardInterrupt:
    print("\n✅ Server stopped successfully!")
except Exception as e:
    print(f"❌ Error: {e}")
    print("💡 Try running: python app.py")