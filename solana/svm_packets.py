"""QA/4 transaction boundaries. Does not select accounts, amounts or signatures."""
def packets(start, payload):
    if start not in (0, 1952) or type(payload) is not bytes or len(payload) != 5261:
        raise ValueError('PROOF_SHAPE')
    def uploads(off, size):
        return tuple(bytes([101]) + i.to_bytes(2, 'little') + payload[i:min(i+700, off+size)]
                     for i in range(off, off+size, 700))
    # First part shares the opening or the preceding proof's last transaction.
    initial, stride = (480, 800) if not start else (509, 700)
    first = uploads(start, initial)
    pos = start + initial
    middle = []
    while len(payload)-pos > stride:
        middle.append(uploads(pos, stride))
        pos += stride
    # The remaining bytes travel with verification stages 0 and 1.
    return first, tuple(middle), uploads(pos, len(payload)-pos)


def requested_units(ops, program, sequence):
    if type(sequence) is not int or not 0 <= sequence < 256:
        raise ValueError('SEQUENCE')
    limits = (1350000, 1200000, 1200000, 850000)
    phases = [op.data[0] for op in ops if op.program_id == program and op.data[0] < 8]
    if phases:
        if phases not in ([0,1], [2,3], [4,5], [6,7]):
            raise ValueError('PHASE_ORDER')
        limit = limits[phases[0]//2]
    else:
        limit = 50000 if any(op.program_id == program for op in ops) else 200000
    return limit - sequence
