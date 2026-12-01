"""Start the reading analysis API without opening a terminal window."""

import os
import sys
import traceback
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
LOG_FILE = PROJECT_ROOT / "server_error.log"


try:
    import uvicorn

    os.chdir(PROJECT_ROOT)
    log_stream = (PROJECT_ROOT / "server_runtime.log").open("a", encoding="utf-8")
    sys.stdout = log_stream
    sys.stderr = log_stream
    uvicorn.run(
        "scripts.end_to_end_demo:app",
        host="0.0.0.0",
        port=8000,
        reload=False,
        use_colors=False,
    )
except Exception:
    LOG_FILE.write_text(traceback.format_exc(), encoding="utf-8")
