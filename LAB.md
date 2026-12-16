# 05  -  Loopback service inventory & exception handling (`ConnectionRefusedError` vs `OSError`)

**Level:** Moderate · **Time:** 55 minutes

Run single-terminal **`python tools/inventory_one_port.py --self-test`** (which opens two safe ephemeral `127.0.0.1` sockets and probes one closed port) OR run dual-terminal `serve_one.py` + `inventory_one_port.py 127.0.0.1 8765`. Notice how separating `ConnectionRefusedError` (`closed`) from `socket.timeout` (`filtered`) inside `OSError` avoids masking network errors!

## Part 1: Hands-On Tasks (Submit on EZ Learn)

*The numbered questions for this lab are on its EZ Learn lab page (learn.epochzero.net/games/lab). Work from the files in this folder and type your answers there.*
