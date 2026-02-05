import asyncio
import time


class DigitalTwin:
    def __init__(self):
        self.temp_limit = 75.0  # Celsius
        self.current_limit = 50.0  # Amperes
        self.is_running = True

    async def update_state(self, sensor_type, value):
        print(f"\n[1. Update State] {sensor_type} changed to {value}")

    async def run_AI(self, sensor_type, value):
        # AI predicts if this trend will lead to a failure
        print(f"[2. Run AI] Predicting risk for {value}...")
        await asyncio.sleep(0.1)  # Simulate AI processing time
        return value > self.temp_limit or value > self.current_limit

    async def validate_physics(self, value):
        # Check against physical laws (e.g., Ohms Law or Heat Transfer)
        print(f"[3. Validate Physics] Checking if {value} is physically possible...")
        return True

    async def trigger_breaker_logic(self, delay=2):
        print(f"⏳ BREAKER DELAY: Waiting {delay}s to confirm fault...")
        await asyncio.sleep(delay)
        print("🔥 ACTION: Breaker Tripped! System Isolated.")

    async def handle_event(self, sensor_type, value):
        """The Core Logic Flow"""
        # STEP 1: Update State
        await self.update_state(sensor_type, value)

        # STEP 2: Validate Physics (Is the data even real?)
        if await self.validate_physics(value):

            # STEP 3: Run AI (Is this event dangerous?)
            threat_detected = await self.run_AI(sensor_type, value)

            if threat_detected:
                if sensor_type == "CURRENT":
                    # Non-blocking delay for the breaker
                    asyncio.create_task(self.trigger_breaker_logic())
                else:
                    print(f"⚠️ ALERT: {sensor_type} exceeds limits!")


# --- Simulation of Events ---
async def main():
    twin = DigitalTwin()

    # Event 1: Normal Temp (AI says okay)
    await twin.handle_event("TEMP", 30.5)

    # Event 2: Current Spike (Triggers Physics -> AI -> Breaker)
    await twin.handle_event("CURRENT", 85.0)

    # Keeping the script alive to see the breaker trip after the delay
    await asyncio.sleep(3)


if __name__ == "__main__":
    asyncio.run(main())