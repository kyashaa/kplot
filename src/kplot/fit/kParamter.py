from dataclasses import dataclass
from typing import Optional

# 構造体の代わり
@dataclass
class kParameter:

    Name: str
    Value: float

    Lower: Optional[float] = None
    Upper: Optional[float] = None

    Step: Optional[float] = None

    Fixed: bool = False