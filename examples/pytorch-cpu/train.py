"""Fit a line on CPU and fail the Job if training does not converge."""

import torch
from torch import nn


def main() -> None:
    torch.set_num_threads(1)
    torch.manual_seed(42)
    x = torch.linspace(-1, 1, 128).reshape(-1, 1)
    y = 3 * x + 2
    model = nn.Linear(1, 1)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.2)
    criterion = nn.MSELoss()

    for step in range(1, 51):
        optimizer.zero_grad()
        loss = criterion(model(x), y)
        loss.backward()
        optimizer.step()
        if step == 1 or step % 10 == 0:
            print(f"step={step} loss={loss.item():.8f}")

    with torch.no_grad():
        torch.testing.assert_close(model(x), y, atol=0.01, rtol=0)
    print("Training passed on CPU")


if __name__ == "__main__":
    main()
