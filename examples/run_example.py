# NOTE: on the actual hub, robot.py and this file are uploaded together as
# flat files (no folders) via code.pybricks.com, so this import works as-is
# on the hub. If running this file's logic on a regular computer instead —
# e.g. for review or adapting it — add the src/ folder to your path first:
#   import sys, os
#   sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))
from robot import Robot, Port


def main():
    bot = Robot()

    bot.gyro_reset()
    bot.straight(475, 400, 0)
    bot.turn_point(45)
    bot.move_attachment(Port.B, 90, 400)
    bot.sleepms(1000)
    bot.straight(150, 400, 45)
    bot.move_attachment(Port.B, -100, 600)
    bot.straight(-90, 400, 45)
    bot.turn_point(-45)
    bot.move_attachment(Port.B, 100, 90, False)
    bot.straight(130, 100, -45)
    bot.move_attachment(Port.B, -100, 300)
    bot.straight(35, 100, -45)
    bot.straight(-45, 100, -45)
    bot.turn_point(0)
    bot.move_attachment(Port.F, -175, 400)
    bot.straight(-225, 300, 0)
    bot.straight(150, 300, 0)
    bot.straight(-110, 300, 0)
    bot.move_attachment(Port.F, 175, 300)
    bot.straight(-350, 700, 0)
    
    bot.print_diagnostic_report()
    bot.voltage_report()
if __name__ == "__main__":
    main()
