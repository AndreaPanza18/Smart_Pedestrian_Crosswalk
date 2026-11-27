"""
Simulated RPi.GPIO module (mock.GPIO) for PC development and automated unit testing.
Supports BOARD and BCM modes, digital input/output, pull-up/down, event detection, and PWM.
"""

BOARD = 10
BCM = 11

OUT = 0
IN = 1

LOW = 0
HIGH = 1

PUD_OFF = 20
PUD_DOWN = 21
PUD_UP = 22

RISING = 31
FALLING = 32
BOTH = 33

_mode = None
_warnings = True
_pin_modes = {}
_pin_states = {}
_event_callbacks = {}


def setmode(mode):
    global _mode
    if mode not in (BOARD, BCM):
        raise ValueError("Invalid GPIO mode specified.")
    _mode = mode


def getmode():
    return _mode


def setwarnings(flag: bool):
    global _warnings
    _warnings = bool(flag)


def setup(channel, direction, pull_up_down=PUD_OFF, initial=None):
    if direction not in (IN, OUT):
        raise ValueError("Direction must be IN or OUT.")
    _pin_modes[channel] = direction
    if initial is not None and direction == OUT:
        _pin_states[channel] = initial
    elif channel not in _pin_states:
        _pin_states[channel] = HIGH if pull_up_down == PUD_UP else LOW


def input(channel):
    return _pin_states.get(channel, LOW)


def output(channel, state):
    _pin_states[channel] = HIGH if state else LOW


def cleanup(channel=None):
    global _mode
    if channel is None:
        _mode = None
        _pin_modes.clear()
        _pin_states.clear()
        _event_callbacks.clear()
    else:
        _pin_modes.pop(channel, None)
        _pin_states.pop(channel, None)
        _event_callbacks.pop(channel, None)


def add_event_detect(channel, edge, callback=None, bouncetime=None):
    _event_callbacks[channel] = (edge, callback, bouncetime)


def remove_event_detect(channel):
    _event_callbacks.pop(channel, None)


class PWM:
    def __init__(self, channel: int, frequency: float):
        self.channel = channel
        self.frequency = frequency
        self.duty_cycle = 0.0
        self.running = False

    def start(self, duty_cycle: float):
        self.duty_cycle = float(duty_cycle)
        self.running = True

    def ChangeDutyCycle(self, duty_cycle: float):
        self.duty_cycle = float(duty_cycle)

    def ChangeFrequency(self, frequency: float):
        self.frequency = float(frequency)

    def stop(self):
        self.running = False
