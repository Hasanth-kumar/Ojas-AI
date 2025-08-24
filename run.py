#!/usr/bin/env python3
"""
Simple launcher script for Ojas AI
Run this to start the chatbot interface
"""

import os
import sys

def main():
    """Launch Ojas AI chatbot"""
    print("🌟 Starting Ojas AI - Your Mental Health Companion...")
    print("📱 Launching chatbot interface...")
    print("🌐 The app will open in your browser at: http://localhost:7860")
    print("⏹️  Press Ctrl+C to stop the application")
    print("-" * 50)
    
    try:
        # Import and run the main application
        from app import create_chatbot
        demo = create_chatbot()
        # Try different ports if 7860 is busy
        ports_to_try = [7860, 7861, 7862, 7863, 7864]
        
        for port in ports_to_try:
            try:
                print(f"🌐 Trying to launch on port {port}...")
                demo.launch(
                    server_name="0.0.0.0",
                    server_port=port,
                    share=False,
                    show_error=True,
                    quiet=False
                )
                break
            except OSError as e:
                if "address already in use" in str(e).lower() or "10048" in str(e):
                    print(f"⚠️  Port {port} is busy, trying next port...")
                    continue
                else:
                    raise e
    except KeyboardInterrupt:
        print("\n🛑 Ojas AI stopped by user")
        print("👋 Thank you for using Ojas AI!")
    except Exception as e:
        print(f"❌ Error starting Ojas AI: {e}")
        print("🔧 Please check your installation and try again")
        sys.exit(1)

if __name__ == "__main__":
    main()
