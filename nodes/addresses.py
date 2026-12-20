"""IoX node addresses for Rachio zones and schedules.

Addresses are limited to 14 characters. The controller address is the
12-character MAC, which leaves 2 characters for the child suffix.
"""

# Zones 10-16 use a 2-character suffix, the same width as a schedule suffix.
ZONE_SCHEDULE_SUFFIXES = {str(n) for n in range(10, 17)}


def zone_address(controller_address, zone_number):
    return '{}{}'.format(controller_address, zone_number)


def schedule_address(controller_address, schedule_id, used):
    """Pick a stable 14-character schedule address that is not in *used*.

    Prefer the last two hex characters of the schedule id, which is the
    address existing installs already use. Skip suffixes 10-16 when those
    addresses are reserved for zones, and skip any suffix already taken.
    """
    hexid = str(schedule_id).replace('-', '').lower()
    pairs = []
    if len(hexid) >= 2:
        pairs.append(hexid[-2:])
    for i in range(0, max(len(hexid) - 1, 0), 2):
        pair = hexid[i:i + 2]
        if len(pair) == 2 and pair not in pairs:
            pairs.append(pair)

    for pair in pairs:
        addr = controller_address + pair
        if addr not in used and len(addr) <= 14:
            used.add(addr)
            return addr

    for a in '0123456789abcdef':
        for b in '0123456789abcdef':
            addr = controller_address + a + b
            if addr not in used:
                used.add(addr)
                return addr

    raise ValueError('No free schedule address for {}'.format(schedule_id))
