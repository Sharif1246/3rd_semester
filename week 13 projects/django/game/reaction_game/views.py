"""Views for the session-based reaction-time game."""

import random
import time

from django.shortcuts import render


def index(request):
    message = "Press Start when you are ready."
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "start":
            message = "Wait for the signal..."
            time.sleep(random.uniform(1.8, 4.2))
            request.session["phase"] = "ready"
            request.session["signal_time"] = time.perf_counter()
            message = "CLICK NOW!"
        elif action == "click":
            if request.session.get("phase") == "ready":
                signal_time = request.session.pop("signal_time", None)
                request.session["phase"] = "idle"
                if signal_time is not None:
                    elapsed_ms = (time.perf_counter() - float(signal_time)) * 1000
                    request.session["last_time"] = round(elapsed_ms)
                    best_time = request.session.get("best_time")
                    if best_time is None or elapsed_ms < best_time:
                        request.session["best_time"] = round(elapsed_ms)
                    message = "Good reaction! Start another round when ready."
                else:
                    message = "The round expired. Press Start to try again."
            else:
                message = "Start a round first, then click when the signal appears."

    context = {
        "message": message,
        "ready": request.session.get("phase") == "ready",
        "last_time": request.session.get("last_time"),
        "best_time": request.session.get("best_time"),
    }
    return render(request, "reaction_game/index.html", context)
