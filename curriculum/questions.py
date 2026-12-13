"""Cambridge 9618 Paper 4 practical questions, data files, test harnesses, and mark schemes."""

QUESTIONS = [
    # -------------------------------------------------------------------------
    # MODULE 1: FOUNDATIONS
    # -------------------------------------------------------------------------
    {
        "id": "q-foundations-records",
        "topicId": "foundations",
        "title": "Student Record Array & String Parser",
        "difficulty": "Foundation",
        "marks": 8,
        "isMockExam": False,
        "prompt": (
            "A school stores student results as formatted strings like `\"S104-Amina-86\"`.\n\n"
            "**(a)** Declare a record class `StudentRecord` with attributes `StudentID` (string), `Name` (string), and `Mark` (integer). `[2]`\n\n"
            "**(b)** Write a function `ParseStudents(RawLines)` that takes a list of formatted strings, splits/slices each string, creates a fixed-size list of `StudentRecord` objects, and returns the list. `[3]`\n\n"
            "**(c)** Write a function `GetTopStudent(Students)` that returns the `Name` of the student with the highest `Mark` (or `\"\"` if empty). `[3]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "class StudentRecord:\n"
            "    def __init__(self, StudentID=\"\", Name=\"\", Mark=0):\n"
            "        # DECLARE StudentID : STRING\n"
            "        # DECLARE Name : STRING\n"
            "        # DECLARE Mark : INTEGER\n"
            "        pass\n\n"
            "def ParseStudents(RawLines):\n"
            "    # Parse each 'ID-Name-Mark' string into a StudentRecord list\n"
            "    pass\n\n"
            "def GetTopStudent(Students):\n"
            "    # Return the Name of the student with the highest Mark\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Sample = [\"S101-Liam-74\", \"S102-Amina-91\", \"S103-Noah-83\"]\n"
            "    Records = ParseStudents(Sample)\n"
            "    print(\"Top student:\", GetTopStudent(Records))\n"
        ),
        "hints": [
            "Use `Line.strip().split(\"-\")` to extract `[StudentID, Name, MarkStr]`, and convert `MarkStr` with `int(...)`.",
            "Pre-allocate `[None] * len(RawLines)` and assign `Records[i] = StudentRecord(...)` to mirror Cambridge fixed arrays.",
            "Track `BestIndex = 0` and compare `Students[i].Mark > Students[BestIndex].Mark`.",
        ],
        "solutionCode": (
            "class StudentRecord:\n"
            "    def __init__(self, StudentID=\"\", Name=\"\", Mark=0):\n"
            "        # DECLARE StudentID : STRING\n"
            "        # DECLARE Name : STRING\n"
            "        # DECLARE Mark : INTEGER\n"
            "        self.StudentID = StudentID\n"
            "        self.Name = Name\n"
            "        self.Mark = Mark\n\n"
            "def ParseStudents(RawLines):\n"
            "    # DECLARE Records : ARRAY OF StudentRecord\n"
            "    Records = [None] * len(RawLines)\n"
            "    for i in range(len(RawLines)):\n"
            "        Parts = RawLines[i].strip().split(\"-\")\n"
            "        Records[i] = StudentRecord(Parts[0], Parts[1], int(Parts[2]))\n"
            "    return Records\n\n"
            "def GetTopStudent(Students):\n"
            "    if len(Students) == 0:\n"
            "        return \"\"\n"
            "    BestIndex = 0\n"
            "    for i in range(1, len(Students)):\n"
            "        if Students[i].Mark > Students[BestIndex].Mark:\n"
            "            BestIndex = i\n"
            "    return Students[BestIndex].Name\n\n"
            "if __name__ == \"__main__\":\n"
            "    Sample = [\"S101-Liam-74\", \"S102-Amina-91\", \"S103-Noah-83\"]\n"
            "    Records = ParseStudents(Sample)\n"
            "    print(\"Top student:\", GetTopStudent(Records))\n"
        ),
        "markScheme": [
            "[1] `StudentRecord` defines `__init__` with `StudentID`, `Name`, `Mark`",
            "[1] Attributes correctly assigned to `self` with appropriate default/parameter values",
            "[1] `ParseStudents` splits each line by `\"-\"`",
            "[1] `Mark` converted to `int`",
            "[1] `StudentRecord` instances stored in returned list of matching length",
            "[1] `GetTopStudent` handles empty list safely returning `\"\"`",
            "[1] Linear scan compares `.Mark` attributes accurately",
            "[1] Returns `.Name` of highest-scoring student",
        ],
        "tests": [
            {
                "name": "StudentRecord attributes & types",
                "marks": 2,
                "script": (
                    "import solution\n"
                    "r = solution.StudentRecord('S101', 'Liam', 74)\n"
                    "assert r.StudentID == 'S101' and r.Name == 'Liam' and r.Mark == 74\n"
                ),
            },
            {
                "name": "ParseStudents parses formatted strings into records",
                "marks": 3,
                "script": (
                    "import solution\n"
                    "recs = solution.ParseStudents(['S101-Liam-74', 'S102-Amina-91'])\n"
                    "assert len(recs) == 2\n"
                    "assert isinstance(recs[1], solution.StudentRecord)\n"
                    "assert recs[1].Name == 'Amina' and recs[1].Mark == 91 and isinstance(recs[1].Mark, int)\n"
                ),
            },
            {
                "name": "GetTopStudent finds highest scorer and handles empty input",
                "marks": 3,
                "script": (
                    "import solution\n"
                    "recs = solution.ParseStudents(['S1-A-55', 'S2-B-98', 'S3-C-77'])\n"
                    "assert solution.GetTopStudent(recs) == 'B'\n"
                    "assert solution.GetTopStudent([]) == ''\n"
                ),
            },
        ],
    },
    {
        "id": "q-foundations-2dgrid",
        "topicId": "foundations",
        "title": "2D Cinema Seat Grid & Validation",
        "difficulty": "Foundation",
        "marks": 8,
        "isMockExam": False,
        "prompt": (
            "A cinema booking system uses a 2D array `Seats` with **5 rows (0–4)** and **4 columns (0–3)**.\n\n"
            "**(a)** Write `CreateGrid()` that returns a 5×4 2D array initialised to `\"Empty\"` **without** row-aliasing bugs. `[2]`\n\n"
            "**(b)** Write `BookSeat(Grid, Row, Col, CustomerName)` that validates `0 <= Row <= 4` and `0 <= Col <= 3`. "
            "If valid and the seat is `\"Empty\"`, assign `CustomerName` and return `True`; otherwise return `False`. `[4]`\n\n"
            "**(c)** Write `CountAvailable(Grid)` that counts and returns the number of `\"Empty\"` seats. `[2]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "def CreateGrid():\n"
            "    # DECLARE Grid : ARRAY[0:4, 0:3] OF STRING\n"
            "    pass\n\n"
            "def BookSeat(Grid, Row, Col, CustomerName):\n"
            "    pass\n\n"
            "def CountAvailable(Grid):\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Seats = CreateGrid()\n"
            "    print(BookSeat(Seats, 2, 1, \"Zara\"))\n"
            "    print(\"Available:\", CountAvailable(Seats))\n"
        ),
        "hints": [
            "Use `[[ \"Empty\" for _ in range(4)] for _ in range(5)]` so every row is an independent list.",
            "Check bounds BEFORE indexing `Grid[Row][Col]` to avoid `IndexError`.",
            "Loop over all 5 rows and 4 columns with nested `for` loops to count `\"Empty\"`.",
        ],
        "solutionCode": (
            "def CreateGrid():\n"
            "    # DECLARE Grid : ARRAY[0:4, 0:3] OF STRING\n"
            "    return [[\"Empty\" for _ in range(4)] for _ in range(5)]\n\n"
            "def BookSeat(Grid, Row, Col, CustomerName):\n"
            "    if Row < 0 or Row > 4 or Col < 0 or Col > 3:\n"
            "        return False\n"
            "    if Grid[Row][Col] != \"Empty\":\n"
            "        return False\n"
            "    Grid[Row][Col] = CustomerName\n"
            "    return True\n\n"
            "def CountAvailable(Grid):\n"
            "    Count = 0\n"
            "    for r in range(5):\n"
            "        for c in range(4):\n"
            "            if Grid[r][c] == \"Empty\":\n"
            "                Count += 1\n"
            "    return Count\n\n"
            "if __name__ == \"__main__\":\n"
            "    Seats = CreateGrid()\n"
            "    print(BookSeat(Seats, 2, 1, \"Zara\"))\n"
            "    print(\"Available:\", CountAvailable(Seats))\n"
        ),
        "markScheme": [
            "[1] Correct dimensions: 5 rows by 4 columns filled with `\"Empty\"`",
            "[1] Independent row objects (modifying one cell does not mutate other rows)",
            "[1] Boundary check `0 <= Row <= 4` and `0 <= Col <= 3`",
            "[1] Checks whether `Grid[Row][Col] == \"Empty\"`",
            "[1] Assigns `CustomerName` and returns `True` on success",
            "[1] Returns `False` on out-of-bounds or already-booked seat",
            "[1] Nested loops iterate all 20 cells",
            "[1] Correctly accumulates and returns available count",
        ],
        "tests": [
            {
                "name": "CreateGrid dimensions and no row-aliasing",
                "marks": 2,
                "script": (
                    "import solution\n"
                    "g = solution.CreateGrid()\n"
                    "assert len(g) == 5 and all(len(row) == 4 for row in g)\n"
                    "g[0][0] = 'Test'\n"
                    "assert g[1][0] == 'Empty', 'Row aliasing detected! Use list comprehension.'\n"
                ),
            },
            {
                "name": "BookSeat validates bounds, double-booking, and updates grid",
                "marks": 4,
                "script": (
                    "import solution\n"
                    "g = solution.CreateGrid()\n"
                    "assert solution.BookSeat(g, 0, 0, 'Ali') is True\n"
                    "assert g[0][0] == 'Ali'\n"
                    "assert solution.BookSeat(g, 0, 0, 'Bob') is False\n"
                    "assert solution.BookSeat(g, -1, 0, 'Bob') is False\n"
                    "assert solution.BookSeat(g, 5, 2, 'Bob') is False\n"
                    "assert solution.BookSeat(g, 2, 4, 'Bob') is False\n"
                ),
            },
            {
                "name": "CountAvailable returns accurate remaining seats",
                "marks": 2,
                "script": (
                    "import solution\n"
                    "g = solution.CreateGrid()\n"
                    "assert solution.CountAvailable(g) == 20\n"
                    "solution.BookSeat(g, 4, 3, 'Sam')\n"
                    "solution.BookSeat(g, 1, 2, 'Mia')\n"
                    "assert solution.CountAvailable(g) == 18\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 2: SEARCHING & SORTING
    # -------------------------------------------------------------------------
    {
        "id": "q-search-binary",
        "topicId": "searching-sorting",
        "title": "Iterative & Recursive Binary Search",
        "difficulty": "Foundation",
        "marks": 10,
        "isMockExam": False,
        "prompt": (
            "Given a sorted ascending integer array `DataArray`:\n\n"
            "**(a)** Write an iterative function `BinarySearch(DataArray, Target)` that returns the 0-based index of `Target`, "
            "or `-1` if `Target` is not present. `[5]`\n\n"
            "**(b)** Write a recursive function `RecursiveBinarySearch(DataArray, Low, High, Target)` that performs the same "
            "search recursively and returns the index or `-1`. `[5]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "def BinarySearch(DataArray, Target):\n"
            "    pass\n\n"
            "def RecursiveBinarySearch(DataArray, Low, High, Target):\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Numbers = [4, 11, 19, 25, 38, 42, 67, 89]\n"
            "    print(BinarySearch(Numbers, 42))\n"
            "    print(RecursiveBinarySearch(Numbers, 0, len(Numbers) - 1, 15))\n"
        ),
        "hints": [
            "Initialise `Low = 0` and `High = len(DataArray) - 1`, and loop `while Low <= High:`.",
            "Always compute `Mid = (Low + High) // 2` using integer floor division `//`.",
            "In the recursive version, the base case is `if Low > High: return -1`, and remember `return` on recursive calls!",
        ],
        "solutionCode": (
            "def BinarySearch(DataArray, Target):\n"
            "    Low = 0\n"
            "    High = len(DataArray) - 1\n"
            "    while Low <= High:\n"
            "        Mid = (Low + High) // 2\n"
            "        if DataArray[Mid] == Target:\n"
            "            return Mid\n"
            "        elif DataArray[Mid] < Target:\n"
            "            Low = Mid + 1\n"
            "        else:\n"
            "            High = Mid - 1\n"
            "    return -1\n\n"
            "def RecursiveBinarySearch(DataArray, Low, High, Target):\n"
            "    if Low > High:\n"
            "        return -1\n"
            "    Mid = (Low + High) // 2\n"
            "    if DataArray[Mid] == Target:\n"
            "        return Mid\n"
            "    elif DataArray[Mid] < Target:\n"
            "        return RecursiveBinarySearch(DataArray, Mid + 1, High, Target)\n"
            "    else:\n"
            "        return RecursiveBinarySearch(DataArray, Low, Mid - 1, Target)\n\n"
            "if __name__ == \"__main__\":\n"
            "    Numbers = [4, 11, 19, 25, 38, 42, 67, 89]\n"
            "    print(BinarySearch(Numbers, 42))\n"
            "    print(RecursiveBinarySearch(Numbers, 0, len(Numbers) - 1, 15))\n"
        ),
        "markScheme": [
            "[1] `BinarySearch` initialises `Low = 0` and `High = len - 1`",
            "[1] Loop condition `Low <= High`",
            "[1] `Mid = (Low + High) // 2`",
            "[1] Correctly narrows `Low = Mid + 1` or `High = Mid - 1`",
            "[1] Returns `Mid` if found and `-1` if not found",
            "[1] `RecursiveBinarySearch` base case `Low > High` returns `-1`",
            "[1] Computes `Mid` and returns `Mid` when `DataArray[Mid] == Target`",
            "[1] Recursive call for upper half `(Mid + 1, High)` with `return`",
            "[1] Recursive call for lower half `(Low, Mid - 1)` with `return`",
            "[1] Works on boundary indices (first, last, single-element, and empty array)",
        ],
        "tests": [
            {
                "name": "Iterative BinarySearch finds first, middle, last, and missing targets",
                "marks": 5,
                "script": (
                    "import solution\n"
                    "arr = [4, 11, 19, 25, 38, 42, 67, 89]\n"
                    "assert solution.BinarySearch(arr, 4) == 0\n"
                    "assert solution.BinarySearch(arr, 89) == 7\n"
                    "assert solution.BinarySearch(arr, 25) == 3\n"
                    "assert solution.BinarySearch(arr, 50) == -1\n"
                    "assert solution.BinarySearch([], 10) == -1\n"
                ),
            },
            {
                "name": "RecursiveBinarySearch actually recurses and matches iterative results",
                "marks": 5,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.RecursiveBinarySearch)\n"
                    "assert 'RecursiveBinarySearch(' in src.split('def RecursiveBinarySearch', 1)[1]\n"
                    "arr = [4, 11, 19, 25, 38, 42, 67, 89]\n"
                    "assert solution.RecursiveBinarySearch(arr, 0, len(arr) - 1, 4) == 0\n"
                    "assert solution.RecursiveBinarySearch(arr, 0, len(arr) - 1, 89) == 7\n"
                    "assert solution.RecursiveBinarySearch(arr, 0, len(arr) - 1, 42) == 5\n"
                    "assert solution.RecursiveBinarySearch(arr, 0, len(arr) - 1, 1) == -1\n"
                    "assert solution.RecursiveBinarySearch([], 0, -1, 1) == -1\n"
                ),
            },
        ],
    },
    {
        "id": "q-sort-bubble-records",
        "topicId": "searching-sorting",
        "title": "Optimised Bubble Sort on Player Objects",
        "difficulty": "Intermediate",
        "marks": 10,
        "isMockExam": False,
        "prompt": (
            "A game leaderboard stores objects of class `Player`:\n\n"
            "**(a)** Define `class Player` with attributes `Name` (string) and `Score` (integer). `[2]`\n\n"
            "**(b)** Write a procedure `BubbleSortPlayers(Players)` that sorts the list **in-place** in **descending order** "
            "of `Score` using an optimised Bubble Sort (with a `Swapped` flag and shrinking boundary). Do NOT use Python's `.sort()` or `sorted()`. `[8]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "class Player:\n"
            "    def __init__(self, Name, Score):\n"
            "        self.Name = Name\n"
            "        self.Score = Score\n\n"
            "def BubbleSortPlayers(Players):\n"
            "    # Sort Players descending by Score using optimised Bubble Sort\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Board = [Player(\"Kai\", 120), Player(\"Zoe\", 340), Player(\"Leo\", 210)]\n"
            "    BubbleSortPlayers(Board)\n"
            "    for p in Board:\n"
            "        print(p.Name, p.Score)\n"
        ),
        "hints": [
            "For descending order, swap when `Players[i].Score < Players[i + 1].Score`.",
            "Swap the entire `Player` objects (`Players[i], Players[i + 1] = Players[i + 1], Players[i]`), not just `.Score`!",
            "Decrement `Boundary` after each outer pass and exit early if `Swapped == False`.",
        ],
        "solutionCode": (
            "class Player:\n"
            "    def __init__(self, Name, Score):\n"
            "        self.Name = Name\n"
            "        self.Score = Score\n\n"
            "def BubbleSortPlayers(Players):\n"
            "    Boundary = len(Players) - 1\n"
            "    Swapped = True\n"
            "    while Swapped and Boundary > 0:\n"
            "        Swapped = False\n"
            "        for i in range(Boundary):\n"
            "            if Players[i].Score < Players[i + 1].Score:\n"
            "                Temp = Players[i]\n"
            "                Players[i] = Players[i + 1]\n"
            "                Players[i + 1] = Temp\n"
            "                Swapped = True\n"
            "        Boundary -= 1\n\n"
            "if __name__ == \"__main__\":\n"
            "    Board = [Player(\"Kai\", 120), Player(\"Zoe\", 340), Player(\"Leo\", 210)]\n"
            "    BubbleSortPlayers(Board)\n"
            "    for p in Board:\n"
            "        print(p.Name, p.Score)\n"
        ),
        "markScheme": [
            "[2] `Player` class properly stores `Name` and `Score`",
            "[1] Outer loop runs until no swaps occur or boundary reaches 0",
            "[1] `Swapped` flag reset to `False` at start of each pass",
            "[1] Inner loop iterates `0` to `Boundary - 1`",
            "[1] Compares `Players[i].Score < Players[i + 1].Score` for descending order",
            "[2] Swaps entire `Player` objects in-place (preserving Name-Score pairing)",
            "[1] Sets `Swapped = True` when a swap occurs",
            "[1] Decrements `Boundary` after each pass & handles empty/1-element lists",
        ],
        "tests": [
            {
                "name": "Sorts objects descending while preserving Name-Score pairing",
                "marks": 6,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.BubbleSortPlayers)\n"
                    "assert '.sort(' not in src and 'sorted(' not in src, 'Must implement Bubble Sort manually'\n"
                    "arr = [solution.Player('Kai', 120), solution.Player('Zoe', 340), solution.Player('Leo', 210), solution.Player('Ada', 340)]\n"
                    "solution.BubbleSortPlayers(arr)\n"
                    "assert [p.Score for p in arr] == [340, 340, 210, 120]\n"
                    "assert set((p.Name, p.Score) for p in arr) == {('Kai', 120), ('Zoe', 340), ('Leo', 210), ('Ada', 340)}\n"
                ),
            },
            {
                "name": "Handles empty, single-element, and reverse-sorted lists",
                "marks": 4,
                "script": (
                    "import solution\n"
                    "e = []\n"
                    "solution.BubbleSortPlayers(e)\n"
                    "assert e == []\n"
                    "s = [solution.Player('Solo', 50)]\n"
                    "solution.BubbleSortPlayers(s)\n"
                    "assert s[0].Name == 'Solo'\n"
                    "rev = [solution.Player(str(i), i) for i in range(1, 6)]\n"
                    "solution.BubbleSortPlayers(rev)\n"
                    "assert [p.Score for p in rev] == [5, 4, 3, 2, 1]\n"
                ),
            },
        ],
    },
    {
        "id": "q-sort-insertion",
        "topicId": "searching-sorting",
        "title": "Insertion Sort (Ascending Strings)",
        "difficulty": "Intermediate",
        "marks": 10,
        "isMockExam": False,
        "prompt": (
            "Write a procedure `InsertionSort(Names)` that sorts a list of strings **in-place** in alphabetical (ascending) "
            "order using the **Insertion Sort** algorithm. Do NOT use `.sort()` or `sorted()`. `[10]`\n\n"
            "*Cambridge Hint:* Remember to guard `j >= 0` **before** accessing `Names[j]` so Python never wraps to negative indices!"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "def InsertionSort(Names):\n"
            "    # Sort Names in-place in ascending alphabetical order\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Cities = [\"Zurich\", \"Cairo\", \"London\", \"Athens\", \"Tokyo\"]\n"
            "    InsertionSort(Cities)\n"
            "    print(Cities)\n"
        ),
        "hints": [
            "Outer loop: `for i in range(1, len(Names)):` and save `Key = Names[i]`.",
            "Set `j = i - 1`, then `while j >= 0 and Names[j] > Key:` shift `Names[j + 1] = Names[j]` and `j -= 1`.",
            "After the `while` loop ends, place `Names[j + 1] = Key`.",
        ],
        "solutionCode": (
            "def InsertionSort(Names):\n"
            "    for i in range(1, len(Names)):\n"
            "        Key = Names[i]\n"
            "        j = i - 1\n"
            "        while j >= 0 and Names[j] > Key:\n"
            "            Names[j + 1] = Names[j]\n"
            "            j -= 1\n"
            "        Names[j + 1] = Key\n\n"
            "if __name__ == \"__main__\":\n"
            "    Cities = [\"Zurich\", \"Cairo\", \"London\", \"Athens\", \"Tokyo\"]\n"
            "    InsertionSort(Cities)\n"
            "    print(Cities)\n"
        ),
        "markScheme": [
            "[2] Outer loop starts at index `1` through `len(Names) - 1`",
            "[2] Stores current element `Key = Names[i]` and initialises `j = i - 1`",
            "[2] Inner `while` loop checks `j >= 0` first AND `Names[j] > Key`",
            "[2] Shifts elements right (`Names[j + 1] = Names[j]`) and decrements `j`",
            "[2] Inserts `Key` into `Names[j + 1]`",
        ],
        "tests": [
            {
                "name": "InsertionSort sorts lists of strings in-place without built-ins",
                "marks": 6,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.InsertionSort)\n"
                    "assert '.sort(' not in src and 'sorted(' not in src\n"
                    "data = ['Zurich', 'Cairo', 'London', 'Athens', 'Tokyo']\n"
                    "solution.InsertionSort(data)\n"
                    "assert data == ['Athens', 'Cairo', 'London', 'Tokyo', 'Zurich']\n"
                ),
            },
            {
                "name": "Handles duplicates, already sorted, reverse sorted, and empty lists",
                "marks": 4,
                "script": (
                    "import solution\n"
                    "d1 = ['Bob', 'Alice', 'Bob', 'Aaron']\n"
                    "solution.InsertionSort(d1)\n"
                    "assert d1 == ['Aaron', 'Alice', 'Bob', 'Bob']\n"
                    "d2 = []\n"
                    "solution.InsertionSort(d2)\n"
                    "assert d2 == []\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 3: LINEAR ADTs
    # -------------------------------------------------------------------------
    {
        "id": "q-adt-stack",
        "topicId": "linear-adts",
        "title": "Bounded Stack with StackPointer",
        "difficulty": "Foundation",
        "marks": 10,
        "isMockExam": False,
        "prompt": (
            "A Stack holds up to **10 integers** in a global array `StackData` with `StackPointer` initialised to `0` "
            "(pointing to the next free position).\n\n"
            "**(a)** Declare `StackData` (10 integers initialised to `0`) and `StackPointer = 0`. `[2]`\n\n"
            "**(b)** Write `Push(Value)` that pushes `Value` onto the stack and returns `True`, or returns `False` if the stack is full. `[4]`\n\n"
            "**(c)** Write `Pop()` that removes and returns the top value from the stack, or returns `-1` if the stack is empty. `[4]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "# DECLARE StackData : ARRAY[0:9] OF INTEGER\n"
            "# DECLARE StackPointer : INTEGER\n"
            "StackData = [0] * 10\n"
            "StackPointer = 0\n\n"
            "def Push(Value):\n"
            "    global StackPointer\n"
            "    pass\n\n"
            "def Pop():\n"
            "    global StackPointer\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Push(10)\n"
            "    Push(25)\n"
            "    print(Pop())\n"
            "    print(Pop())\n"
            "    print(Pop())\n"
        ),
        "hints": [
            "Overflow occurs when `StackPointer == 10` (or `len(StackData)`).",
            "In `Push`, store `StackData[StackPointer] = Value` FIRST, then increment `StackPointer += 1`.",
            "In `Pop`, check `if StackPointer == 0: return -1`, otherwise decrement `StackPointer -= 1` FIRST, then return `StackData[StackPointer]`.",
        ],
        "solutionCode": (
            "# DECLARE StackData : ARRAY[0:9] OF INTEGER\n"
            "# DECLARE StackPointer : INTEGER\n"
            "StackData = [0] * 10\n"
            "StackPointer = 0\n\n"
            "def Push(Value):\n"
            "    global StackPointer\n"
            "    if StackPointer == 10:\n"
            "        return False\n"
            "    StackData[StackPointer] = Value\n"
            "    StackPointer += 1\n"
            "    return True\n\n"
            "def Pop():\n"
            "    global StackPointer\n"
            "    if StackPointer == 0:\n"
            "        return -1\n"
            "    StackPointer -= 1\n"
            "    return StackData[StackPointer]\n\n"
            "if __name__ == \"__main__\":\n"
            "    Push(10)\n"
            "    Push(25)\n"
            "    print(Pop())\n"
            "    print(Pop())\n"
            "    print(Pop())\n"
        ),
        "markScheme": [
            "[2] Global `StackData` of length 10 and `StackPointer = 0`",
            "[1] `Push` checks full condition `StackPointer == 10` and returns `False`",
            "[2] `Push` stores `Value` at `StackPointer` and increments `StackPointer`",
            "[1] `Push` returns `True` on success",
            "[1] `Pop` checks empty condition `StackPointer == 0` and returns `-1`",
            "[2] `Pop` decrements `StackPointer` before reading `StackData[StackPointer]`",
            "[1] `Pop` returns popped value (LIFO order)",
        ],
        "tests": [
            {
                "name": "Initial array size & LIFO Push/Pop order",
                "marks": 5,
                "script": (
                    "import solution\n"
                    "assert len(solution.StackData) == 10\n"
                    "solution.StackPointer = 0\n"
                    "assert solution.Push(100) is True\n"
                    "assert solution.Push(200) is True\n"
                    "assert solution.StackPointer == 2\n"
                    "assert solution.Pop() == 200\n"
                    "assert solution.Pop() == 100\n"
                ),
            },
            {
                "name": "Overflow and Underflow boundaries",
                "marks": 5,
                "script": (
                    "import solution\n"
                    "solution.StackPointer = 0\n"
                    "assert solution.Pop() == -1\n"
                    "for i in range(10):\n"
                    "    assert solution.Push(i + 1) is True\n"
                    "assert solution.Push(999) is False\n"
                    "assert solution.Pop() == 10\n"
                ),
            },
        ],
    },
    {
        "id": "q-adt-circular-queue",
        "topicId": "linear-adts",
        "title": "Circular Queue with Modular Wrap-Around",
        "difficulty": "Intermediate",
        "marks": 12,
        "isMockExam": False,
        "prompt": (
            "A **Circular Queue** stores up to **5 strings** in `QueueArray` with `HeadPointer = 0`, `TailPointer = 0`, and `NumberItems = 0`.\n\n"
            "**(a)** Declare the global array `QueueArray` (size 5, `\"\"`) and the three integer pointers/counters. `[2]`\n\n"
            "**(b)** Write `Enqueue(DataToAdd)` which inserts at `TailPointer`, wraps `TailPointer` using `% 5`, increments `NumberItems`, "
            "and returns `True` — or returns `False` if the queue is full. `[5]`\n\n"
            "**(c)** Write `Dequeue()` which returns `\"Empty\"` if the queue has 0 items; otherwise removes and returns the front item, "
            "wraps `HeadPointer` using `% 5`, and decrements `NumberItems`. `[5]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "QueueArray = [\"\"] * 5\n"
            "HeadPointer = 0\n"
            "TailPointer = 0\n"
            "NumberItems = 0\n\n"
            "def Enqueue(DataToAdd):\n"
            "    global TailPointer, NumberItems\n"
            "    pass\n\n"
            "def Dequeue():\n"
            "    global HeadPointer, NumberItems\n"
            "    pass\n"
        ),
        "hints": [
            "Queue is full when `NumberItems == 5` (not when `TailPointer == 5`, because it wraps!).",
            "Wrap pointers with `TailPointer = (TailPointer + 1) % 5` and `HeadPointer = (HeadPointer + 1) % 5`.",
            "Remember to save the item `Item = QueueArray[HeadPointer]` before advancing `HeadPointer`.",
        ],
        "solutionCode": (
            "QueueArray = [\"\"] * 5\n"
            "HeadPointer = 0\n"
            "TailPointer = 0\n"
            "NumberItems = 0\n\n"
            "def Enqueue(DataToAdd):\n"
            "    global TailPointer, NumberItems\n"
            "    if NumberItems == 5:\n"
            "        return False\n"
            "    QueueArray[TailPointer] = DataToAdd\n"
            "    TailPointer = (TailPointer + 1) % 5\n"
            "    NumberItems += 1\n"
            "    return True\n\n"
            "def Dequeue():\n"
            "    global HeadPointer, NumberItems\n"
            "    if NumberItems == 0:\n"
            "        return \"Empty\"\n"
            "    Item = QueueArray[HeadPointer]\n"
            "    HeadPointer = (HeadPointer + 1) % 5\n"
            "    NumberItems -= 1\n"
            "    return Item\n"
        ),
        "markScheme": [
            "[2] Declares `QueueArray` of size 5 and `HeadPointer = 0`, `TailPointer = 0`, `NumberItems = 0`",
            "[1] `Enqueue` checks `NumberItems == 5` and returns `False`",
            "[2] `Enqueue` stores `DataToAdd` at `TailPointer` and increments `NumberItems`",
            "[2] `Enqueue` wraps `TailPointer` using `(TailPointer + 1) % 5` and returns `True`",
            "[1] `Dequeue` checks `NumberItems == 0` and returns `\"Empty\"`",
            "[2] `Dequeue` saves `QueueArray[HeadPointer]` and decrements `NumberItems`",
            "[2] `Dequeue` wraps `HeadPointer` using `(HeadPointer + 1) % 5` and returns item",
        ],
        "tests": [
            {
                "name": "FIFO order and full/empty checks",
                "marks": 6,
                "script": (
                    "import solution\n"
                    "solution.HeadPointer = solution.TailPointer = solution.NumberItems = 0\n"
                    "assert solution.Dequeue() == 'Empty'\n"
                    "for ch in ['A', 'B', 'C', 'D', 'E']:\n"
                    "    assert solution.Enqueue(ch) is True\n"
                    "assert solution.Enqueue('F') is False\n"
                    "assert solution.Dequeue() == 'A'\n"
                    "assert solution.Dequeue() == 'B'\n"
                ),
            },
            {
                "name": "Circular wrap-around after dequeuing",
                "marks": 6,
                "script": (
                    "import solution\n"
                    "solution.HeadPointer = solution.TailPointer = solution.NumberItems = 0\n"
                    "for ch in ['A', 'B', 'C', 'D', 'E']:\n"
                    "    solution.Enqueue(ch)\n"
                    "assert solution.Dequeue() == 'A'\n"
                    "assert solution.Dequeue() == 'B'\n"
                    "assert solution.Enqueue('F') is True\n"
                    "assert solution.Enqueue('G') is True\n"
                    "assert solution.Enqueue('H') is False\n"
                    "out = [solution.Dequeue() for _ in range(5)]\n"
                    "assert out == ['C', 'D', 'E', 'F', 'G']\n"
                    "assert solution.Dequeue() == 'Empty'\n"
                ),
            },
        ],
    },
    {
        "id": "q-adt-linked-list",
        "topicId": "linear-adts",
        "title": "Array-Based Ordered Linked List",
        "difficulty": "Exam Standard",
        "marks": 14,
        "isMockExam": False,
        "prompt": (
            "A classic Cambridge 9618 Paper 4 task: implement an **ascending ordered Linked List** stored in an array of `Node` objects.\n\n"
            "**(a)** Define `class Node` with `Data` (int) and `NextNode` (int). Initialise `LinkedList` (10 nodes chained as free list `0->1->...->9->-1`), `StartPointer = -1`, `EmptyList = 0`. `[3]`\n\n"
            "**(b)** Write `InsertOrdered(Value)` that takes a free node from `EmptyList`, inserts `Value` into `LinkedList` maintaining **ascending order** (handling empty list, new head, middle, and tail), and returns `True` (or `False` if full). `[6]`\n\n"
            "**(c)** Write `DeleteNode(Value)` that removes the first node equal to `Value`, updates `StartPointer` or `Previous.NextNode`, returns the freed index to the front of `EmptyList`, and returns `True` (or `False` if not found). Also write `GetListValues()` returning a Python list of values in linked order. `[5]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "class Node:\n"
            "    def __init__(self, Data=0, NextNode=-1):\n"
            "        self.Data = Data\n"
            "        self.NextNode = NextNode\n\n"
            "LinkedList = [Node(0, i + 1) for i in range(9)] + [Node(0, -1)]\n"
            "StartPointer = -1\n"
            "EmptyList = 0\n\n"
            "def InsertOrdered(Value):\n"
            "    global StartPointer, EmptyList\n"
            "    pass\n\n"
            "def DeleteNode(Value):\n"
            "    global StartPointer, EmptyList\n"
            "    pass\n\n"
            "def GetListValues():\n"
            "    pass\n"
        ),
        "hints": [
            "In `InsertOrdered`: if `EmptyList == -1`, return `False`. Pop free node: `NewPtr = EmptyList; EmptyList = LinkedList[EmptyList].NextNode`.",
            "Walk `Current = StartPointer` with `Previous = -1` while `Current != -1 and LinkedList[Current].Data < Value`.",
            "If `Previous == -1`, insert at front (`LinkedList[NewPtr].NextNode = StartPointer; StartPointer = NewPtr`); else link after `Previous`.",
            "In `DeleteNode`: when found at `Current`, bypass it, then return `Current` to `EmptyList`: `LinkedList[Current].NextNode = EmptyList; EmptyList = Current`.",
        ],
        "solutionCode": (
            "class Node:\n"
            "    def __init__(self, Data=0, NextNode=-1):\n"
            "        self.Data = Data\n"
            "        self.NextNode = NextNode\n\n"
            "LinkedList = [Node(0, i + 1) for i in range(9)] + [Node(0, -1)]\n"
            "StartPointer = -1\n"
            "EmptyList = 0\n\n"
            "def InsertOrdered(Value):\n"
            "    global StartPointer, EmptyList\n"
            "    if EmptyList == -1:\n"
            "        return False\n"
            "    NewPtr = EmptyList\n"
            "    EmptyList = LinkedList[EmptyList].NextNode\n"
            "    LinkedList[NewPtr].Data = Value\n"
            "    Previous = -1\n"
            "    Current = StartPointer\n"
            "    while Current != -1 and LinkedList[Current].Data < Value:\n"
            "        Previous = Current\n"
            "        Current = LinkedList[Current].NextNode\n"
            "    if Previous == -1:\n"
            "        LinkedList[NewPtr].NextNode = StartPointer\n"
            "        StartPointer = NewPtr\n"
            "    else:\n"
            "        LinkedList[NewPtr].NextNode = Current\n"
            "        LinkedList[Previous].NextNode = NewPtr\n"
            "    return True\n\n"
            "def DeleteNode(Value):\n"
            "    global StartPointer, EmptyList\n"
            "    Previous = -1\n"
            "    Current = StartPointer\n"
            "    while Current != -1 and LinkedList[Current].Data != Value:\n"
            "        Previous = Current\n"
            "        Current = LinkedList[Current].NextNode\n"
            "    if Current == -1:\n"
            "        return False\n"
            "    if Previous == -1:\n"
            "        StartPointer = LinkedList[Current].NextNode\n"
            "    else:\n"
            "        LinkedList[Previous].NextNode = LinkedList[Current].NextNode\n"
            "    LinkedList[Current].NextNode = EmptyList\n"
            "    EmptyList = Current\n"
            "    return True\n\n"
            "def GetListValues():\n"
            "    Result = []\n"
            "    Current = StartPointer\n"
            "    while Current != -1:\n"
            "        Result.append(LinkedList[Current].Data)\n"
            "        Current = LinkedList[Current].NextNode\n"
            "    return Result\n"
        ),
        "markScheme": [
            "[3] `Node` class, 10-node free list chain, `StartPointer = -1`, `EmptyList = 0`",
            "[1] `InsertOrdered` checks full list (`EmptyList == -1`) and allocates free node",
            "[2] Advances `EmptyList` and traverses with `Previous`/`Current` to sorted spot",
            "[3] Correctly handles front insertion (`StartPointer = NewPtr`) and middle/tail insertion",
            "[2] `DeleteNode` searches and handles missing value returning `False`",
            "[2] Unlinks head or interior node correctly and returns freed index to `EmptyList`",
            "[1] `GetListValues` traverses via `NextNode` until `-1`",
        ],
        "tests": [
            {
                "name": "Ordered insertion into empty, front, middle, tail, and full list",
                "marks": 8,
                "script": (
                    "import solution\n"
                    "for v in [30, 10, 50, 20, 40]:\n"
                    "    assert solution.InsertOrdered(v) is True\n"
                    "assert solution.GetListValues() == [10, 20, 30, 40, 50]\n"
                    "for v in [5, 15, 25, 35, 45]:\n"
                    "    assert solution.InsertOrdered(v) is True\n"
                    "assert solution.InsertOrdered(99) is False\n"
                    "assert solution.GetListValues() == [5, 10, 15, 20, 25, 30, 35, 40, 45, 50]\n"
                ),
            },
            {
                "name": "Deletion returns free nodes so new insertions succeed",
                "marks": 6,
                "script": (
                    "import solution\n"
                    "for v in [30, 10, 50, 20, 40, 5, 15, 25, 35, 45]:\n"
                    "    solution.InsertOrdered(v)\n"
                    "assert solution.DeleteNode(999) is False\n"
                    "assert solution.DeleteNode(5) is True\n"
                    "assert solution.DeleteNode(30) is True\n"
                    "assert solution.DeleteNode(50) is True\n"
                    "assert solution.GetListValues() == [10, 15, 20, 25, 35, 40, 45]\n"
                    "assert solution.InsertOrdered(28) is True\n"
                    "assert solution.GetListValues() == [10, 15, 20, 25, 28, 35, 40, 45]\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 4: NON-LINEAR ADTs & HASHING
    # -------------------------------------------------------------------------
    {
        "id": "q-tree-bst",
        "topicId": "nonlinear-adts",
        "title": "Binary Search Tree (2D Array) & Traversals",
        "difficulty": "Exam Standard",
        "marks": 14,
        "isMockExam": False,
        "prompt": (
            "A Binary Search Tree of up to **20 integers** is stored in a 2D array `ArrayNodes` where each entry is `[LeftPointer, Data, RightPointer]` "
            "(initialised to `[-1, 0, -1]`), with `RootPointer = -1` and `FreeNode = 0`.\n\n"
            "**(a)** Write `AddNode(Value)` that inserts `Value` into `ArrayNodes` at `FreeNode`, links it to the correct parent's Left or Right pointer, "
            "increments `FreeNode`, and returns `True` (or `False` if `FreeNode >= 20`). `[7]`\n\n"
            "**(b)** Write recursive `InOrder(Root, OutputList)` that appends node values to `OutputList` in **In-order** sequence. `[4]`\n\n"
            "**(c)** Write `SearchBST(Root, Target)` returning the node index of `Target` or `-1` if not found. `[3]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "ArrayNodes = [[-1, 0, -1] for _ in range(20)]\n"
            "RootPointer = -1\n"
            "FreeNode = 0\n\n"
            "def AddNode(Value):\n"
            "    global RootPointer, FreeNode\n"
            "    pass\n\n"
            "def InOrder(Root, OutputList):\n"
            "    pass\n\n"
            "def SearchBST(Root, Target):\n"
            "    pass\n"
        ),
        "hints": [
            "If `RootPointer == -1`, set `RootPointer = FreeNode` directly!",
            "Otherwise walk `Current = RootPointer`: if `Value < ArrayNodes[Current][1]`, go left (`[0]`); if `ArrayNodes[Current][0] == -1`, attach `FreeNode` there!",
            "In `InOrder(Root, OutputList)`: if `Root == -1: return`, recurse `ArrayNodes[Root][0]`, append `ArrayNodes[Root][1]`, recurse `ArrayNodes[Root][2]`.",
        ],
        "solutionCode": (
            "ArrayNodes = [[-1, 0, -1] for _ in range(20)]\n"
            "RootPointer = -1\n"
            "FreeNode = 0\n\n"
            "def AddNode(Value):\n"
            "    global RootPointer, FreeNode\n"
            "    if FreeNode >= 20:\n"
            "        return False\n"
            "    ArrayNodes[FreeNode] = [-1, Value, -1]\n"
            "    if RootPointer == -1:\n"
            "        RootPointer = FreeNode\n"
            "    else:\n"
            "        Current = RootPointer\n"
            "        Placed = False\n"
            "        while not Placed:\n"
            "            if Value < ArrayNodes[Current][1]:\n"
            "                if ArrayNodes[Current][0] == -1:\n"
            "                    ArrayNodes[Current][0] = FreeNode\n"
            "                    Placed = True\n"
            "                else:\n"
            "                    Current = ArrayNodes[Current][0]\n"
            "            else:\n"
            "                if ArrayNodes[Current][2] == -1:\n"
            "                    ArrayNodes[Current][2] = FreeNode\n"
            "                    Placed = True\n"
            "                else:\n"
            "                    Current = ArrayNodes[Current][2]\n"
            "    FreeNode += 1\n"
            "    return True\n\n"
            "def InOrder(Root, OutputList):\n"
            "    if Root == -1:\n"
            "        return\n"
            "    InOrder(ArrayNodes[Root][0], OutputList)\n"
            "    OutputList.append(ArrayNodes[Root][1])\n"
            "    InOrder(ArrayNodes[Root][2], OutputList)\n\n"
            "def SearchBST(Root, Target):\n"
            "    Current = Root\n"
            "    while Current != -1:\n"
            "        if ArrayNodes[Current][1] == Target:\n"
            "            return Current\n"
            "        elif Target < ArrayNodes[Current][1]:\n"
            "            Current = ArrayNodes[Current][0]\n"
            "        else:\n"
            "            Current = ArrayNodes[Current][2]\n"
            "    return -1\n"
        ),
        "markScheme": [
            "[1] `AddNode` checks `FreeNode >= 20`",
            "[1] Initialises `ArrayNodes[FreeNode]` with `[-1, Value, -1]`",
            "[1] Sets `RootPointer` when tree is empty",
            "[3] Traverses left (`<`) or right (`>=`) until `-1` leaf pointer and links `FreeNode`",
            "[1] Increments `FreeNode` and returns `True`",
            "[4] `InOrder` handles `Root == -1` base case and visits Left, Root, Right recursively",
            "[3] `SearchBST` traverses tree by comparing `Target` and returns index or `-1`",
        ],
        "tests": [
            {
                "name": "AddNode builds valid BST and InOrder produces sorted output",
                "marks": 10,
                "script": (
                    "import solution\n"
                    "for x in [20, 5, 15, 30, 9, 18, 25]:\n"
                    "    assert solution.AddNode(x) is True\n"
                    "out = []\n"
                    "solution.InOrder(solution.RootPointer, out)\n"
                    "assert out == [5, 9, 15, 18, 20, 25, 30]\n"
                    "assert solution.RootPointer == 0\n"
                ),
            },
            {
                "name": "SearchBST finds existing indices and returns -1 for missing",
                "marks": 4,
                "script": (
                    "import solution\n"
                    "assert solution.SearchBST(-1, 20) == -1\n"
                    "for x in [20, 5, 15, 30, 9, 18, 25]:\n"
                    "    solution.AddNode(x)\n"
                    "idx = solution.SearchBST(solution.RootPointer, 18)\n"
                    "assert idx != -1 and solution.ArrayNodes[idx][1] == 18\n"
                    "assert solution.SearchBST(solution.RootPointer, 999) == -1\n"
                ),
            },
        ],
    },
    {
        "id": "q-hash-linear-probe",
        "topicId": "nonlinear-adts",
        "title": "Hash Table with Linear Probing",
        "difficulty": "Intermediate",
        "marks": 10,
        "isMockExam": False,
        "prompt": (
            "A Hash Table `HashTable` of size **10** stores `(Key, Name)` tuples (initially `[None] * 10`).\n\n"
            "**(a)** Write `HashKey(Key)` returning `Key % 10`. `[1]`\n\n"
            "**(b)** Write `InsertRecord(Key, Name)` using linear probing `(Index + 1) % 10` to handle collisions. "
            "Return `True` if inserted, or `False` if the table is full. `[5]`\n\n"
            "**(c)** Write `FindRecord(Key)` using the same linear-probing sequence to return the matching `Name`, or `\"Not Found\"` if absent. `[4]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "HashTable = [None] * 10\n\n"
            "def HashKey(Key):\n"
            "    pass\n\n"
            "def InsertRecord(Key, Name):\n"
            "    pass\n\n"
            "def FindRecord(Key):\n"
            "    pass\n"
        ),
        "hints": [
            "Store `(Key, Name)` in `HashTable[Index]` when `HashTable[Index] is None`.",
            "Track `Start = Index` so if `(Index + 1) % 10 == Start`, you stop and return `False` / `\"Not Found\"`.",
            "In `FindRecord`, if `HashTable[Index] is None`, the key cannot be further along the probe chain — return `\"Not Found\"` immediately!",
        ],
        "solutionCode": (
            "HashTable = [None] * 10\n\n"
            "def HashKey(Key):\n"
            "    return Key % 10\n\n"
            "def InsertRecord(Key, Name):\n"
            "    Index = HashKey(Key)\n"
            "    Start = Index\n"
            "    while HashTable[Index] is not None:\n"
            "        Index = (Index + 1) % 10\n"
            "        if Index == Start:\n"
            "            return False\n"
            "    HashTable[Index] = (Key, Name)\n"
            "    return True\n\n"
            "def FindRecord(Key):\n"
            "    Index = HashKey(Key)\n"
            "    Start = Index\n"
            "    while HashTable[Index] is not None:\n"
            "        if HashTable[Index][0] == Key:\n"
            "            return HashTable[Index][1]\n"
            "        Index = (Index + 1) % 10\n"
            "        if Index == Start:\n"
            "            break\n"
            "    return \"Not Found\"\n"
        ),
        "markScheme": [
            "[1] `HashKey` returns `Key % 10`",
            "[2] `InsertRecord` computes initial hash and probes linearly `(Index + 1) % 10`",
            "[2] Detects full table (`Index == Start`) and inserts `(Key, Name)` tuple",
            "[1] `InsertRecord` returns `True`/`False`",
            "[2] `FindRecord` probes until matching key or `None`",
            "[2] Handles wrap-around full-table search without infinite loop; returns `Name` or `\"Not Found\"`",
        ],
        "tests": [
            {
                "name": "Hashing, collision resolution via linear probing, and lookup",
                "marks": 6,
                "script": (
                    "import solution\n"
                    "assert solution.HashKey(27) == 7\n"
                    "assert solution.InsertRecord(17, 'Alice') is True\n"
                    "assert solution.InsertRecord(27, 'Bob') is True\n"
                    "assert solution.InsertRecord(9, 'Eve') is True\n"
                    "assert solution.InsertRecord(19, 'Dan') is True\n"
                    "assert solution.HashTable[7] == (17, 'Alice')\n"
                    "assert solution.HashTable[8] == (27, 'Bob')\n"
                    "assert solution.HashTable[0] == (19, 'Dan')\n"
                    "assert solution.FindRecord(27) == 'Bob'\n"
                    "assert solution.FindRecord(19) == 'Dan'\n"
                    "assert solution.FindRecord(37) == 'Not Found'\n"
                ),
            },
            {
                "name": "Full table detection in InsertRecord and FindRecord",
                "marks": 4,
                "script": (
                    "import solution\n"
                    "for k in range(100, 110):\n"
                    "    assert solution.InsertRecord(k, f'U{k}') is True\n"
                    "assert solution.InsertRecord(999, 'Overflow') is False\n"
                    "assert solution.FindRecord(999) == 'Not Found'\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 5: RECURSION
    # -------------------------------------------------------------------------
    {
        "id": "q-rec-unknown",
        "topicId": "recursion",
        "title": "Recursive Unknown(X, Y) & Iterative Conversion",
        "difficulty": "Intermediate",
        "marks": 8,
        "isMockExam": False,
        "prompt": (
            "A classic Cambridge Paper 4 question tests converting between recursion and iteration:\n\n"
            "**(a)** Implement the recursive function `Unknown(X, Y)` that returns `1` if `X == Y`; if `X < Y`, returns `Unknown(X + 1, Y) * 2`; "
            "if `X > Y`, returns `Unknown(X - 1, Y) // 2`. `[4]`\n\n"
            "**(b)** Write an **iterative** version `IterativeUnknown(X, Y)` (using a `while` loop, NO recursion) that returns the exact same value. `[4]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "def Unknown(X, Y):\n"
            "    pass\n\n"
            "def IterativeUnknown(X, Y):\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    print(Unknown(10, 15), IterativeUnknown(10, 15))\n"
            "    print(Unknown(15, 10), IterativeUnknown(15, 10))\n"
        ),
        "hints": [
            "In `Unknown(10, 15)`, it multiplies by 2 five times -> `32`. In `Unknown(15, 10)`, it integer-divides `1` by `2` -> `0`!",
            "For `IterativeUnknown`, count steps `Total = 1`: while `X != Y`: if `X < Y` do `X += 1; Total *= 2`, else `X -= 1; Total //= 2`.",
        ],
        "solutionCode": (
            "def Unknown(X, Y):\n"
            "    if X < Y:\n"
            "        return Unknown(X + 1, Y) * 2\n"
            "    elif X == Y:\n"
            "        return 1\n"
            "    else:\n"
            "        return Unknown(X - 1, Y) // 2\n\n"
            "def IterativeUnknown(X, Y):\n"
            "    Total = 1\n"
            "    while X != Y:\n"
            "        if X < Y:\n"
            "            X += 1\n"
            "            Total = Total * 2\n"
            "        else:\n"
            "            X -= 1\n"
            "            Total = Total // 2\n"
            "    return Total\n\n"
            "if __name__ == \"__main__\":\n"
            "    print(Unknown(10, 15), IterativeUnknown(10, 15))\n"
            "    print(Unknown(15, 10), IterativeUnknown(15, 10))\n"
        ),
        "markScheme": [
            "[1] `Unknown` base case `X == Y` returns `1`",
            "[2] `X < Y` recurses with `(X + 1, Y)` multiplied by `2`",
            "[1] `X > Y` recurses with `(X - 1, Y) // 2`",
            "[1] `IterativeUnknown` initialises `Total = 1`",
            "[2] `while X != Y` loop updates `X` and applies `* 2` or `// 2`",
            "[1] Returns `Total` matching recursive output in all cases",
        ],
        "tests": [
            {
                "name": "Recursive Unknown handles <, ==, and > cases",
                "marks": 4,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.Unknown)\n"
                    "assert 'Unknown(' in src.split('def Unknown', 1)[1]\n"
                    "assert solution.Unknown(10, 15) == 32\n"
                    "assert solution.Unknown(10, 10) == 1\n"
                    "assert solution.Unknown(15, 10) == 0\n"
                ),
            },
            {
                "name": "IterativeUnknown uses iteration and produces identical outputs",
                "marks": 4,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.IterativeUnknown)\n"
                    "assert 'IterativeUnknown(' not in src.split('def IterativeUnknown', 1)[1]\n"
                    "for x, y in [(10, 15), (10, 10), (15, 10), (3, 7), (12, 11)]:\n"
                    "    assert solution.IterativeUnknown(x, y) == solution.Unknown(x, y)\n"
                ),
            },
        ],
    },
    {
        "id": "q-rec-palindrome-power",
        "topicId": "recursion",
        "title": "Recursive Digit Sum & Recursive Palindrome",
        "difficulty": "Foundation",
        "marks": 8,
        "isMockExam": False,
        "prompt": (
            "Write two purely **recursive** functions (no `for` or `while` loops):\n\n"
            "**(a)** `RecursiveDigitSum(N)` which takes a non-negative integer `N` and returns the sum of its digits (e.g. `472 -> 13`). `[4]`\n\n"
            "**(b)** `IsPalindrome(Text)` which returns `True` if `Text` reads the same forwards and backwards (case-sensitive), else `False` "
            "(compare `Text[0]` and `Text[-1]` and recurse on `Text[1:-1]`). `[4]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "def RecursiveDigitSum(N):\n"
            "    pass\n\n"
            "def IsPalindrome(Text):\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    print(RecursiveDigitSum(472))\n"
            "    print(IsPalindrome(\"racecar\"), IsPalindrome(\"python\"))\n"
        ),
        "hints": [
            "For `RecursiveDigitSum(N)`: base case `if N < 10: return N`; recursive case `return (N % 10) + RecursiveDigitSum(N // 10)`.",
            "For `IsPalindrome(Text)`: base case `if len(Text) <= 1: return True`; if `Text[0] != Text[-1]: return False`; else `return IsPalindrome(Text[1:-1])`.",
        ],
        "solutionCode": (
            "def RecursiveDigitSum(N):\n"
            "    if N < 10:\n"
            "        return N\n"
            "    return (N % 10) + RecursiveDigitSum(N // 10)\n\n"
            "def IsPalindrome(Text):\n"
            "    if len(Text) <= 1:\n"
            "        return True\n"
            "    if Text[0] != Text[-1]:\n"
            "        return False\n"
            "    return IsPalindrome(Text[1:-1])\n\n"
            "if __name__ == \"__main__\":\n"
            "    print(RecursiveDigitSum(472))\n"
            "    print(IsPalindrome(\"racecar\"), IsPalindrome(\"python\"))\n"
        ),
        "markScheme": [
            "[2] `RecursiveDigitSum` base case `N < 10` returns `N`",
            "[2] Recursive step sums `(N % 10) + RecursiveDigitSum(N // 10)`",
            "[2] `IsPalindrome` base case `len(Text) <= 1` returns `True`",
            "[2] Compares outer characters and recurses on `Text[1:-1]`",
        ],
        "tests": [
            {
                "name": "RecursiveDigitSum uses recursion and computes digit sums",
                "marks": 4,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.RecursiveDigitSum)\n"
                    "assert 'for ' not in src and 'while ' not in src\n"
                    "assert solution.RecursiveDigitSum(0) == 0\n"
                    "assert solution.RecursiveDigitSum(9) == 9\n"
                    "assert solution.RecursiveDigitSum(472) == 13\n"
                    "assert solution.RecursiveDigitSum(9999) == 36\n"
                ),
            },
            {
                "name": "IsPalindrome uses recursion without loops or [::-1]",
                "marks": 4,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.IsPalindrome)\n"
                    "assert 'for ' not in src and 'while ' not in src and '[::-1]' not in src\n"
                    "assert solution.IsPalindrome('') is True\n"
                    "assert solution.IsPalindrome('a') is True\n"
                    "assert solution.IsPalindrome('racecar') is True\n"
                    "assert solution.IsPalindrome('abba') is True\n"
                    "assert solution.IsPalindrome('python') is False\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 6: OBJECT-ORIENTED PROGRAMMING
    # -------------------------------------------------------------------------
    {
        "id": "q-oop-treasure-chest",
        "topicId": "oop",
        "title": "TreasureChest Class & Data File Loader",
        "difficulty": "Exam Standard",
        "marks": 14,
        "isMockExam": False,
        "prompt": (
            "Based on a classic Cambridge 9618 Paper 4 question, `TreasureChestData.txt` stores 5 treasure chests "
            "(3 lines per chest: Question, integer Answer, integer Points).\n\n"
            "**(a)** Define `class TreasureChest` with **private** attributes `__Question`, `__Answer`, and `__Points`, "
            "initialised in `__init__(self, Question, Answer, Points)`. `[3]`\n\n"
            "**(b)** Add public methods:\n"
            "- `GetQuestion(self)` returning `__Question`\n"
            "- `CheckAnswer(self, UserAnswer)` returning `True` if `UserAnswer == __Answer`, else `False`\n"
            "- `GetPoints(self, Attempts)` returning `__Points` if `Attempts == 1`, `__Points // 2` if `Attempts == 2`, "
            "`__Points // 4` if `Attempts` is `3` or `4`, and `0` otherwise. `[6]`\n\n"
            "**(c)** Write `ReadData(Filename=\"TreasureChestData.txt\")` which reads the 3-line records using `try/except FileNotFoundError` "
            "and returns a list of `TreasureChest` objects. `[5]`"
        ),
        "files": {
            "TreasureChestData.txt": (
                "2*2\n4\n10\n"
                "10+15\n25\n20\n"
                "100-37\n63\n30\n"
                "12*12\n144\n40\n"
                "81//9\n9\n25\n"
            )
        },
        "defaultStdin": "",
        "starterCode": (
            "class TreasureChest:\n"
            "    def __init__(self, Question, Answer, Points):\n"
            "        # DECLARE PRIVATE Question : STRING\n"
            "        # DECLARE PRIVATE Answer : INTEGER\n"
            "        # DECLARE PRIVATE Points : INTEGER\n"
            "        pass\n\n"
            "    def GetQuestion(self):\n"
            "        pass\n\n"
            "    def CheckAnswer(self, UserAnswer):\n"
            "        pass\n\n"
            "    def GetPoints(self, Attempts):\n"
            "        pass\n\n"
            "def ReadData(Filename=\"TreasureChestData.txt\"):\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Chests = ReadData()\n"
            "    print(\"Loaded chests:\", len(Chests))\n"
            "    if Chests:\n"
            "        print(Chests[0].GetQuestion(), Chests[0].CheckAnswer(4), Chests[0].GetPoints(2))\n"
        ),
        "hints": [
            "Use `self.__Question`, `self.__Answer`, `self.__Points` (double underscore) for true Python private encapsulation.",
            "In `ReadData`, loop `while True: q = f.readline()` — break if `q == \"\"`, then read `a = int(f.readline().strip())` and `p = int(f.readline().strip())`.",
            "Remember integer division `//` in `GetPoints`!",
        ],
        "solutionCode": (
            "class TreasureChest:\n"
            "    def __init__(self, Question, Answer, Points):\n"
            "        # DECLARE PRIVATE Question : STRING\n"
            "        # DECLARE PRIVATE Answer : INTEGER\n"
            "        # DECLARE PRIVATE Points : INTEGER\n"
            "        self.__Question = Question\n"
            "        self.__Answer = Answer\n"
            "        self.__Points = Points\n\n"
            "    def GetQuestion(self):\n"
            "        return self.__Question\n\n"
            "    def CheckAnswer(self, UserAnswer):\n"
            "        return UserAnswer == self.__Answer\n\n"
            "    def GetPoints(self, Attempts):\n"
            "        if Attempts == 1:\n"
            "            return self.__Points\n"
            "        elif Attempts == 2:\n"
            "            return self.__Points // 2\n"
            "        elif Attempts == 3 or Attempts == 4:\n"
            "            return self.__Points // 4\n"
            "        return 0\n\n"
            "def ReadData(Filename=\"TreasureChestData.txt\"):\n"
            "    ArrayTreasure = []\n"
            "    try:\n"
            "        with open(Filename, \"r\") as f:\n"
            "            while True:\n"
            "                Question = f.readline()\n"
            "                if Question == \"\":\n"
            "                    break\n"
            "                Answer = int(f.readline().strip())\n"
            "                Points = int(f.readline().strip())\n"
            "                ArrayTreasure.append(TreasureChest(Question.strip(), Answer, Points))\n"
            "    except FileNotFoundError:\n"
            "        print(\"File not found.\")\n"
            "    return ArrayTreasure\n\n"
            "if __name__ == \"__main__\":\n"
            "    Chests = ReadData()\n"
            "    print(\"Loaded chests:\", len(Chests))\n"
            "    if Chests:\n"
            "        print(Chests[0].GetQuestion(), Chests[0].CheckAnswer(4), Chests[0].GetPoints(2))\n"
        ),
        "markScheme": [
            "[3] `TreasureChest` constructor sets private `__Question`, `__Answer`, `__Points`",
            "[1] `GetQuestion` returns `__Question`",
            "[2] `CheckAnswer` compares `UserAnswer` with `__Answer` returning boolean",
            "[3] `GetPoints` awards full, `// 2`, `// 4`, or `0` points for attempts 1, 2, 3–4, >4",
            "[3] `ReadData` reads 3 lines per object, strips whitespace, converts integers",
            "[2] Wraps file I/O in `try/except FileNotFoundError` and returns object list",
        ],
        "tests": [
            {
                "name": "Private encapsulation & TreasureChest methods",
                "marks": 9,
                "script": (
                    "import solution\n"
                    "c = solution.TreasureChest('5+5', 10, 40)\n"
                    "assert hasattr(c, '_TreasureChest__Question'), 'Attributes must be private (__Name)'\n"
                    "assert hasattr(c, '_TreasureChest__Answer')\n"
                    "assert hasattr(c, '_TreasureChest__Points')\n"
                    "assert c.GetQuestion() == '5+5'\n"
                    "assert c.CheckAnswer(10) is True and c.CheckAnswer(9) is False\n"
                    "assert c.GetPoints(1) == 40\n"
                    "assert c.GetPoints(2) == 20\n"
                    "assert c.GetPoints(3) == 10\n"
                    "assert c.GetPoints(4) == 10\n"
                    "assert c.GetPoints(5) == 0\n"
                ),
            },
            {
                "name": "ReadData loads TreasureChestData.txt and handles missing files",
                "marks": 5,
                "script": (
                    "import solution\n"
                    "chests = solution.ReadData('TreasureChestData.txt')\n"
                    "assert len(chests) == 5\n"
                    "assert chests[0].GetQuestion() == '2*2' and chests[0].CheckAnswer(4)\n"
                    "assert chests[3].GetQuestion() == '12*12' and chests[3].GetPoints(1) == 40\n"
                    "missing = solution.ReadData('DoesNotExist.txt')\n"
                    "assert missing == []\n"
                ),
            },
        ],
    },
    {
        "id": "q-oop-inheritance-character",
        "topicId": "oop",
        "title": "Character Inheritance & Polymorphic Move()",
        "difficulty": "Exam Standard",
        "marks": 15,
        "isMockExam": False,
        "prompt": (
            "Implement an inheritance hierarchy demonstrating **encapsulation**, `super()`, and **polymorphism**:\n\n"
            "**(a)** Define `class Character` with private attributes `__Name` (string), `__XPosition` (int), `__YPosition` (int). "
            "Include getters `GetName()`, `GetXPosition()`, `GetYPosition()` and setters `SetXPosition(Val)`, `SetYPosition(Val)` "
            "(clamping coordinates to `0..10000`!). `[6]`\n\n"
            "**(b)** Add `Move(self, Direction)` to `Character` that changes position by `10` (`\"up\"` -> Y+10, `\"down\"` -> Y-10, `\"left\"` -> X-10, `\"right\"` -> X+10). `[4]`\n\n"
            "**(c)** Define `class BikeCharacter(Character)` calling `super().__init__(...)` and **overriding** `Move(self, Direction)` to move by `20` instead of `10`. `[5]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "class Character:\n"
            "    def __init__(self, Name, XPosition, YPosition):\n"
            "        pass\n\n"
            "    def GetName(self): pass\n"
            "    def GetXPosition(self): pass\n"
            "    def GetYPosition(self): pass\n"
            "    def SetXPosition(self, Val): pass\n"
            "    def SetYPosition(self, Val): pass\n"
            "    def Move(self, Direction): pass\n\n"
            "class BikeCharacter(Character):\n"
            "    def __init__(self, Name, XPosition, YPosition):\n"
            "        pass\n\n"
            "    def Move(self, Direction):\n"
            "        pass\n"
        ),
        "hints": [
            "Clamp in setters: `if Val > 10000: Val = 10000` and `elif Val < 0: Val = 0`.",
            "Notice `BikeCharacter` cannot access `self.__XPosition` directly because it's private to `Character` — call `self.SetXPosition(self.GetXPosition() + 20)`!",
            "Alternatively, `Move` can call `self.SetXPosition(...)` inside `Character` too so clamping automatically applies during movement.",
        ],
        "solutionCode": (
            "class Character:\n"
            "    def __init__(self, Name, XPosition, YPosition):\n"
            "        # DECLARE PRIVATE Name : STRING\n"
            "        # DECLARE PRIVATE XPosition : INTEGER\n"
            "        # DECLARE PRIVATE YPosition : INTEGER\n"
            "        self.__Name = Name\n"
            "        self.__XPosition = XPosition\n"
            "        self.__YPosition = YPosition\n\n"
            "    def GetName(self): return self.__Name\n"
            "    def GetXPosition(self): return self.__XPosition\n"
            "    def GetYPosition(self): return self.__YPosition\n\n"
            "    def SetXPosition(self, Val):\n"
            "        if Val > 10000:\n"
            "            Val = 10000\n"
            "        elif Val < 0:\n"
            "            Val = 0\n"
            "        self.__XPosition = Val\n\n"
            "    def SetYPosition(self, Val):\n"
            "        if Val > 10000:\n"
            "            Val = 10000\n"
            "        elif Val < 0:\n"
            "            Val = 0\n"
            "        self.__YPosition = Val\n\n"
            "    def Move(self, Direction):\n"
            "        if Direction == \"up\":\n"
            "            self.SetYPosition(self.GetYPosition() + 10)\n"
            "        elif Direction == \"down\":\n"
            "            self.SetYPosition(self.GetYPosition() - 10)\n"
            "        elif Direction == \"left\":\n"
            "            self.SetXPosition(self.GetXPosition() - 10)\n"
            "        elif Direction == \"right\":\n"
            "            self.SetXPosition(self.GetXPosition() + 10)\n\n"
            "class BikeCharacter(Character):\n"
            "    def __init__(self, Name, XPosition, YPosition):\n"
            "        super().__init__(Name, XPosition, YPosition)\n\n"
            "    def Move(self, Direction):\n"
            "        if Direction == \"up\":\n"
            "            self.SetYPosition(self.GetYPosition() + 20)\n"
            "        elif Direction == \"down\":\n"
            "            self.SetYPosition(self.GetYPosition() - 20)\n"
            "        elif Direction == \"left\":\n"
            "            self.SetXPosition(self.GetXPosition() - 20)\n"
            "        elif Direction == \"right\":\n"
            "            self.SetXPosition(self.GetXPosition() + 20)\n"
        ),
        "markScheme": [
            "[3] `Character` sets private `__Name`, `__XPosition`, `__YPosition` and provides getters",
            "[3] `SetXPosition` and `SetYPosition` clamp values between `0` and `10000`",
            "[4] `Character.Move` handles all 4 directions by 10 using setters",
            "[2] `BikeCharacter` inherits `Character` and calls `super().__init__`",
            "[3] `BikeCharacter.Move` overrides parent method to move by 20 using parent getters/setters",
        ],
        "tests": [
            {
                "name": "Character private fields, getters, setters, and clamping",
                "marks": 6,
                "script": (
                    "import solution\n"
                    "c = solution.Character('Jack', 50, 50)\n"
                    "assert hasattr(c, '_Character__Name')\n"
                    "assert c.GetName() == 'Jack' and c.GetXPosition() == 50 and c.GetYPosition() == 50\n"
                    "c.SetXPosition(12000)\n"
                    "assert c.GetXPosition() == 10000\n"
                    "c.SetYPosition(-50)\n"
                    "assert c.GetYPosition() == 0\n"
                ),
            },
            {
                "name": "Character.Move & BikeCharacter polymorphic override",
                "marks": 9,
                "script": (
                    "import solution\n"
                    "c = solution.Character('Jack', 50, 50)\n"
                    "b = solution.BikeCharacter('Karla', 100, 100)\n"
                    "assert isinstance(b, solution.Character)\n"
                    "c.Move('up'); c.Move('right')\n"
                    "assert (c.GetXPosition(), c.GetYPosition()) == (60, 60)\n"
                    "b.Move('down'); b.Move('left')\n"
                    "assert (b.GetXPosition(), b.GetYPosition()) == (80, 80)\n"
                    "b.SetXPosition(9995); b.Move('right')\n"
                    "assert b.GetXPosition() == 10000\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 7: FILES & EXCEPTIONS
    # -------------------------------------------------------------------------
    {
        "id": "q-files-highscore",
        "topicId": "files-exceptions",
        "title": "HighScore File Processing & Top-5 Persistence",
        "difficulty": "Intermediate",
        "marks": 12,
        "isMockExam": False,
        "prompt": (
            "`HighScore.txt` contains player scores in `Name,Score` format (e.g. `ABC,420`).\n\n"
            "**(a)** Write `ReadHighScores(Filename=\"HighScore.txt\")` that safely opens the file using `try/except FileNotFoundError` "
            "(and skips malformed lines with `ValueError`), returning a list of `[Name, Score]` pairs where `Score` is an integer. `[5]`\n\n"
            "**(b)** Write `AddAndSaveTop5(ScoresList, NewName, NewScore, OutFile=\"NewHighScore.txt\")` that appends `[NewName, NewScore]`, "
            "sorts the list **descending** by score, keeps at most the **top 5**, writes them to `OutFile` in `Name,Score` format, and returns the top-5 list. `[7]`"
        ),
        "files": {
            "HighScore.txt": (
                "JKL,850\n"
                "MNO,420\n"
                "PQR,990\n"
                "STU,610\n"
                "VWX,300\n"
            )
        },
        "defaultStdin": "",
        "starterCode": (
            "def ReadHighScores(Filename=\"HighScore.txt\"):\n"
            "    pass\n\n"
            "def AddAndSaveTop5(ScoresList, NewName, NewScore, OutFile=\"NewHighScore.txt\"):\n"
            "    pass\n\n"
            "if __name__ == \"__main__\":\n"
            "    Scores = ReadHighScores()\n"
            "    Top5 = AddAndSaveTop5(Scores, \"ZED\", 900)\n"
            "    print(Top5)\n"
        ),
        "hints": [
            "Iterate `for Line in f:`, strip whitespace, ignore empty lines, split by `\",\"`, and cast `int(Parts[1])` inside `try/except ValueError`.",
            "Remember not to mutate the caller's list unexpectedly or sort cleanly with Bubble/Insertion sort or `sorted(Updated, key=lambda x: x[1], reverse=True)[:5]`.",
            "When writing `OutFile`, write `f\"{entry[0]},{entry[1]}\\n\"` for each entry in the top 5.",
        ],
        "solutionCode": (
            "def ReadHighScores(Filename=\"HighScore.txt\"):\n"
            "    Scores = []\n"
            "    try:\n"
            "        with open(Filename, \"r\") as f:\n"
            "            for Line in f:\n"
            "                Line = Line.strip()\n"
            "                if not Line:\n"
            "                    continue\n"
            "                try:\n"
            "                    Parts = Line.split(\",\")\n"
            "                    Scores.append([Parts[0].strip(), int(Parts[1].strip())])\n"
            "                except (ValueError, IndexError):\n"
            "                    continue\n"
            "    except FileNotFoundError:\n"
            "        print(\"File not found:\", Filename)\n"
            "    return Scores\n\n"
            "def AddAndSaveTop5(ScoresList, NewName, NewScore, OutFile=\"NewHighScore.txt\"):\n"
            "    Updated = [list(item) for item in ScoresList]\n"
            "    Updated.append([NewName, NewScore])\n"
            "    # Descending Bubble Sort\n"
            "    for i in range(len(Updated) - 1):\n"
            "        for j in range(len(Updated) - 1 - i):\n"
            "            if Updated[j][1] < Updated[j + 1][1]:\n"
            "                Updated[j], Updated[j + 1] = Updated[j + 1], Updated[j]\n"
            "    Top5 = Updated[:5]\n"
            "    with open(OutFile, \"w\") as f:\n"
            "        for Name, Score in Top5:\n"
            "            f.write(f\"{Name},{Score}\\n\")\n"
            "    return Top5\n\n"
            "if __name__ == \"__main__\":\n"
            "    Scores = ReadHighScores()\n"
            "    Top5 = AddAndSaveTop5(Scores, \"ZED\", 900)\n"
            "    print(Top5)\n"
        ),
        "markScheme": [
            "[2] Opens `Filename` safely with `try/except FileNotFoundError`",
            "[3] Splits CSV lines, strips whitespace, parses int score with `ValueError` handling",
            "[2] Adds new record and sorts all scores descending",
            "[2] Truncates to top 5 records",
            "[3] Writes `Name,Score` lines cleanly to `OutFile` and returns top-5 list",
        ],
        "tests": [
            {
                "name": "ReadHighScores parses valid file and handles missing/corrupt lines",
                "marks": 5,
                "script": (
                    "import solution\n"
                    "res = solution.ReadHighScores('HighScore.txt')\n"
                    "assert res == [['JKL', 850], ['MNO', 420], ['PQR', 990], ['STU', 610], ['VWX', 300]]\n"
                    "assert solution.ReadHighScores('Missing.txt') == []\n"
                    "with open('Bad.txt', 'w') as f:\n"
                    "    f.write('AAA,100\\nBADLINE\\nBBB,notint\\nCCC,200\\n')\n"
                    "assert solution.ReadHighScores('Bad.txt') == [['AAA', 100], ['CCC', 200]]\n"
                ),
            },
            {
                "name": "AddAndSaveTop5 sorts descending, keeps 5, and persists file",
                "marks": 7,
                "script": (
                    "import solution\n"
                    "res = solution.ReadHighScores('HighScore.txt')\n"
                    "top5 = solution.AddAndSaveTop5(res, 'ZED', 900, 'NewHighScore.txt')\n"
                    "assert top5 == [['PQR', 990], ['ZED', 900], ['JKL', 850], ['STU', 610], ['MNO', 420]]\n"
                    "with open('NewHighScore.txt') as f:\n"
                    "    lines = [l.strip() for l in f.readlines() if l.strip()]\n"
                    "assert lines == ['PQR,990', 'ZED,900', 'JKL,850', 'STU,610', 'MNO,420']\n"
                ),
            },
        ],
    },
    {
        "id": "q-files-random-access",
        "topicId": "files-exceptions",
        "title": "Random-Access Binary File (Fixed-Length Struct)",
        "difficulty": "Exam Standard",
        "marks": 12,
        "isMockExam": False,
        "prompt": (
            "Demonstrate **Random (Direct-Access) file processing** using Python's `struct` module with fixed 24-byte records "
            "(`RECORD_FORMAT = \"i20s\"`: 4-byte integer ID + 20-byte UTF-8 name padded with spaces) across **10 slots (0–9)**.\n\n"
            "**(a)** Write `InitRandomFile(Filename)` that creates a binary file with 10 empty slots (`CustID = 0`, `Name = \"\"`). `[3]`\n\n"
            "**(b)** Write `WriteCustomer(Filename, CustID, Name)` that hashes `Slot = CustID % 10`, seeks directly to `Slot * RECORD_SIZE` "
            "in `\"r+b\"` mode, and writes the packed record. `[5]`\n\n"
            "**(c)** Write `ReadCustomer(Filename, CustID)` that seeks to `(CustID % 10) * RECORD_SIZE` and returns `(CustID, Name)` stripped, "
            "or `None` if `FileNotFoundError` occurs. `[4]`"
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "import struct\n\n"
            "RECORD_FORMAT = \"i20s\"\n"
            "RECORD_SIZE = struct.calcsize(RECORD_FORMAT)\n\n"
            "def InitRandomFile(Filename):\n"
            "    pass\n\n"
            "def WriteCustomer(Filename, CustID, Name):\n"
            "    pass\n\n"
            "def ReadCustomer(Filename, CustID):\n"
            "    pass\n"
        ),
        "hints": [
            "Encode fixed string: `Name.encode('utf-8')[:20].ljust(20, b' ')`.",
            "In `WriteCustomer`, open with `\"r+b\"` (not `\"wb\"`!) so existing slots are preserved.",
            "In `ReadCustomer`, unpack with `RecID, RawName = struct.unpack(RECORD_FORMAT, f.read(RECORD_SIZE))` and decode + `.strip()`.",
        ],
        "solutionCode": (
            "import struct\n\n"
            "RECORD_FORMAT = \"i20s\"\n"
            "RECORD_SIZE = struct.calcsize(RECORD_FORMAT)\n\n"
            "def InitRandomFile(Filename):\n"
            "    Blank = struct.pack(RECORD_FORMAT, 0, b\" \" * 20)\n"
            "    with open(Filename, \"wb\") as f:\n"
            "        for _ in range(10):\n"
            "            f.write(Blank)\n\n"
            "def WriteCustomer(Filename, CustID, Name):\n"
            "    Slot = CustID % 10\n"
            "    PackedName = Name.encode(\"utf-8\")[:20].ljust(20, b\" \")\n"
            "    Packed = struct.pack(RECORD_FORMAT, CustID, PackedName)\n"
            "    with open(Filename, \"r+b\") as f:\n"
            "        f.seek(Slot * RECORD_SIZE)\n"
            "        f.write(Packed)\n\n"
            "def ReadCustomer(Filename, CustID):\n"
            "    Slot = CustID % 10\n"
            "    try:\n"
            "        with open(Filename, \"rb\") as f:\n"
            "            f.seek(Slot * RECORD_SIZE)\n"
            "            Data = f.read(RECORD_SIZE)\n"
            "            RecID, RawName = struct.unpack(RECORD_FORMAT, Data)\n"
            "            return (RecID, RawName.decode(\"utf-8\").strip())\n"
            "    except FileNotFoundError:\n"
            "        return None\n"
        ),
        "markScheme": [
            "[3] `InitRandomFile` creates binary file with 10 fixed-size blank records",
            "[2] `WriteCustomer` computes `Slot = CustID % 10` and packs `i20s`",
            "[3] Opens in `\"r+b\"` mode, seeks to `Slot * RECORD_SIZE`, and writes record without overwriting others",
            "[4] `ReadCustomer` seeks directly, unpacks & strips string, and handles `FileNotFoundError`",
        ],
        "tests": [
            {
                "name": "InitRandomFile, direct WriteCustomer (r+b), and direct ReadCustomer",
                "marks": 12,
                "script": (
                    "import os, solution\n"
                    "fn = 'Cust.dat'\n"
                    "solution.InitRandomFile(fn)\n"
                    "assert os.path.getsize(fn) == 10 * solution.RECORD_SIZE\n"
                    "solution.WriteCustomer(fn, 103, 'Tariq')\n"
                    "solution.WriteCustomer(fn, 207, 'Elena')\n"
                    "assert solution.ReadCustomer(fn, 103) == (103, 'Tariq')\n"
                    "assert solution.ReadCustomer(fn, 207) == (207, 'Elena')\n"
                    "assert solution.ReadCustomer(fn, 105) == (0, '')\n"
                    "assert solution.ReadCustomer('NoSuch.dat', 103) is None\n"
                ),
            },
        ],
    },
    # -------------------------------------------------------------------------
    # MODULE 8: FULL 75-MARK PAPER 4 MOCK EXAM (3 QUESTIONS x 25 MARKS)
    # -------------------------------------------------------------------------
    {
        "id": "mock-q1",
        "topicId": "exam-technique",
        "title": "Mock Exam Q1: Warehouse Queue & Insertion Sort",
        "difficulty": "Exam Standard",
        "marks": 25,
        "isMockExam": True,
        "mockPaperOrder": 1,
        "prompt": (
            "### Mock Paper 4 — Question 1 [25 Marks]\n"
            "A dispatch system manages orders from `Orders.txt` (each line: `OrderID,Priority`, where lower number = higher urgency).\n\n"
            "**(a)** Define `class Order` with attributes `OrderID` (string) and `Priority` (int). `[3]`\n\n"
            "**(b)** Implement a circular queue `OrderQueue` of size **8**, with `Head = 0`, `Tail = 0`, `Count = 0`. "
            "Write `EnqueueOrder(Ord)` (returns `True`/`False`) and `DequeueOrder()` (returns `Order` or `None`). `[8]`\n\n"
            "**(c)** Write `LoadOrders(Filename=\"Orders.txt\")` which reads `Orders.txt` safely (`try/except FileNotFoundError`) "
            "and returns a list of `Order` objects. `[6]`\n\n"
            "**(d)** Write `InsertionSortOrders(Orders)` sorting a list of `Order` objects **in-place** in ascending order of `Priority` "
            "(do not use built-in `.sort()`/`sorted()`). `[8]`"
        ),
        "files": {
            "Orders.txt": (
                "ORD-101,3\n"
                "ORD-102,1\n"
                "ORD-103,4\n"
                "ORD-104,2\n"
                "ORD-105,1\n"
            )
        },
        "defaultStdin": "",
        "starterCode": (
            "class Order:\n"
            "    def __init__(self, OrderID, Priority):\n"
            "        pass\n\n"
            "OrderQueue = [None] * 8\n"
            "Head = 0\n"
            "Tail = 0\n"
            "Count = 0\n\n"
            "def EnqueueOrder(Ord):\n"
            "    global Tail, Count\n"
            "    pass\n\n"
            "def DequeueOrder():\n"
            "    global Head, Count\n"
            "    pass\n\n"
            "def LoadOrders(Filename=\"Orders.txt\"):\n"
            "    pass\n\n"
            "def InsertionSortOrders(Orders):\n"
            "    pass\n"
        ),
        "hints": [
            "Keep `Head`, `Tail`, and `Count` modular with `% 8`.",
            "In `InsertionSortOrders`, save `Key = Orders[i]` and compare `Orders[j].Priority > Key.Priority` with `j >= 0` first.",
        ],
        "solutionCode": (
            "class Order:\n"
            "    def __init__(self, OrderID, Priority):\n"
            "        # DECLARE OrderID : STRING\n"
            "        # DECLARE Priority : INTEGER\n"
            "        self.OrderID = OrderID\n"
            "        self.Priority = Priority\n\n"
            "OrderQueue = [None] * 8\n"
            "Head = 0\n"
            "Tail = 0\n"
            "Count = 0\n\n"
            "def EnqueueOrder(Ord):\n"
            "    global Tail, Count\n"
            "    if Count == 8:\n"
            "        return False\n"
            "    OrderQueue[Tail] = Ord\n"
            "    Tail = (Tail + 1) % 8\n"
            "    Count += 1\n"
            "    return True\n\n"
            "def DequeueOrder():\n"
            "    global Head, Count\n"
            "    if Count == 0:\n"
            "        return None\n"
            "    Ord = OrderQueue[Head]\n"
            "    Head = (Head + 1) % 8\n"
            "    Count -= 1\n"
            "    return Ord\n\n"
            "def LoadOrders(Filename=\"Orders.txt\"):\n"
            "    Result = []\n"
            "    try:\n"
            "        with open(Filename, \"r\") as f:\n"
            "            for Line in f:\n"
            "                Line = Line.strip()\n"
            "                if Line:\n"
            "                    Parts = Line.split(\",\")\n"
            "                    Result.append(Order(Parts[0].strip(), int(Parts[1].strip())))\n"
            "    except FileNotFoundError:\n"
            "        print(\"Orders file not found.\")\n"
            "    return Result\n\n"
            "def InsertionSortOrders(Orders):\n"
            "    for i in range(1, len(Orders)):\n"
            "        Key = Orders[i]\n"
            "        j = i - 1\n"
            "        while j >= 0 and Orders[j].Priority > Key.Priority:\n"
            "            Orders[j + 1] = Orders[j]\n"
            "            j -= 1\n"
            "        Orders[j + 1] = Key\n"
        ),
        "markScheme": [
            "[3] `Order` class stores `OrderID` and `Priority`",
            "[8] Circular queue `EnqueueOrder`/`DequeueOrder` handles size 8, `% 8` wrap-around, full/empty returns",
            "[6] `LoadOrders` parses `Orders.txt` cleanly with `FileNotFoundError` protection",
            "[8] `InsertionSortOrders` shifts `Order` objects in-place ascending by `Priority`",
        ],
        "tests": [
            {
                "name": "Order & Circular Queue wrap-around",
                "marks": 11,
                "script": (
                    "import solution\n"
                    "solution.Head = solution.Tail = solution.Count = 0\n"
                    "assert solution.DequeueOrder() is None\n"
                    "for i in range(8):\n"
                    "    assert solution.EnqueueOrder(solution.Order(f'O{i}', i)) is True\n"
                    "assert solution.EnqueueOrder(solution.Order('O9', 9)) is False\n"
                    "assert solution.DequeueOrder().OrderID == 'O0'\n"
                    "assert solution.EnqueueOrder(solution.Order('O8', 8)) is True\n"
                ),
            },
            {
                "name": "LoadOrders & InsertionSortOrders",
                "marks": 14,
                "script": (
                    "import inspect, solution\n"
                    "src = inspect.getsource(solution.InsertionSortOrders)\n"
                    "assert '.sort(' not in src and 'sorted(' not in src\n"
                    "orders = solution.LoadOrders('Orders.txt')\n"
                    "assert len(orders) == 5\n"
                    "solution.InsertionSortOrders(orders)\n"
                    "assert [o.Priority for o in orders] == [1, 1, 2, 3, 4]\n"
                    "assert solution.LoadOrders('Missing.txt') == []\n"
                ),
            },
        ],
    },
    {
        "id": "mock-q2",
        "topicId": "exam-technique",
        "title": "Mock Exam Q2: BST Node Objects & Recursion",
        "difficulty": "Exam Standard",
        "marks": 25,
        "isMockExam": True,
        "mockPaperOrder": 2,
        "prompt": (
            "### Mock Paper 4 — Question 2 [25 Marks]\n"
            "Implement a Binary Search Tree using an array of `TreeNode` objects (capacity **15**).\n\n"
            "**(a)** Define `class TreeNode` with private `__Data`, `__LeftPointer` (default `-1`), `__RightPointer` (default `-1`), "
            "plus `GetData()`, `GetLeft()`, `GetRight()`, `SetLeft(Idx)`, `SetRight(Idx)`. `[6]`\n\n"
            "**(b)** Declare `Tree = [None] * 15`, `RootPointer = -1`, `FreeNode = 0`. Write `InsertNode(Value)` returning `True`/`False`. `[8]`\n\n"
            "**(c)** Write recursive `PostOrder(Root, OutList)` (Left, Right, Root) `[5]` and recursive `CountNodes(Root)` returning the total number of nodes in the subtree `[6]`."
        ),
        "files": {},
        "defaultStdin": "",
        "starterCode": (
            "class TreeNode:\n"
            "    def __init__(self, Data):\n"
            "        pass\n\n"
            "    def GetData(self): pass\n"
            "    def GetLeft(self): pass\n"
            "    def GetRight(self): pass\n"
            "    def SetLeft(self, Idx): pass\n"
            "    def SetRight(self, Idx): pass\n\n"
            "Tree = [None] * 15\n"
            "RootPointer = -1\n"
            "FreeNode = 0\n\n"
            "def InsertNode(Value):\n"
            "    global RootPointer, FreeNode\n"
            "    pass\n\n"
            "def PostOrder(Root, OutList):\n"
            "    pass\n\n"
            "def CountNodes(Root):\n"
            "    pass\n"
        ),
        "hints": [
            "Use `self.__Data`, `self.__LeftPointer = -1`, `self.__RightPointer = -1` inside `TreeNode.__init__`.",
            "In `CountNodes(Root)`: if `Root == -1: return 0`, else `return 1 + CountNodes(Tree[Root].GetLeft()) + CountNodes(Tree[Root].GetRight())`.",
        ],
        "solutionCode": (
            "class TreeNode:\n"
            "    def __init__(self, Data):\n"
            "        self.__Data = Data\n"
            "        self.__LeftPointer = -1\n"
            "        self.__RightPointer = -1\n\n"
            "    def GetData(self): return self.__Data\n"
            "    def GetLeft(self): return self.__LeftPointer\n"
            "    def GetRight(self): return self.__RightPointer\n"
            "    def SetLeft(self, Idx): self.__LeftPointer = Idx\n"
            "    def SetRight(self, Idx): self.__RightPointer = Idx\n\n"
            "Tree = [None] * 15\n"
            "RootPointer = -1\n"
            "FreeNode = 0\n\n"
            "def InsertNode(Value):\n"
            "    global RootPointer, FreeNode\n"
            "    if FreeNode >= 15:\n"
            "        return False\n"
            "    Tree[FreeNode] = TreeNode(Value)\n"
            "    if RootPointer == -1:\n"
            "        RootPointer = FreeNode\n"
            "    else:\n"
            "        Current = RootPointer\n"
            "        while True:\n"
            "            if Value < Tree[Current].GetData():\n"
            "                if Tree[Current].GetLeft() == -1:\n"
            "                    Tree[Current].SetLeft(FreeNode)\n"
            "                    break\n"
            "                Current = Tree[Current].GetLeft()\n"
            "            else:\n"
            "                if Tree[Current].GetRight() == -1:\n"
            "                    Tree[Current].SetRight(FreeNode)\n"
            "                    break\n"
            "                Current = Tree[Current].GetRight()\n"
            "    FreeNode += 1\n"
            "    return True\n\n"
            "def PostOrder(Root, OutList):\n"
            "    if Root == -1:\n"
            "        return\n"
            "    PostOrder(Tree[Root].GetLeft(), OutList)\n"
            "    PostOrder(Tree[Root].GetRight(), OutList)\n"
            "    OutList.append(Tree[Root].GetData())\n\n"
            "def CountNodes(Root):\n"
            "    if Root == -1:\n"
            "        return 0\n"
            "    return 1 + CountNodes(Tree[Root].GetLeft()) + CountNodes(Tree[Root].GetRight())\n"
        ),
        "markScheme": [
            "[6] `TreeNode` private attributes and all 5 getter/setter methods",
            "[8] `InsertNode` respects capacity 15, sets root, and navigates BST via getters/setters",
            "[5] `PostOrder` recursively visits Left, Right, then appends Root",
            "[6] `CountNodes` recursively sums `1 + Left + Right` with `-1 -> 0` base case",
        ],
        "tests": [
            {
                "name": "TreeNode encapsulation & InsertNode capacity",
                "marks": 14,
                "script": (
                    "import solution\n"
                    "n = solution.TreeNode(10)\n"
                    "assert hasattr(n, '_TreeNode__Data') and n.GetLeft() == -1 and n.GetRight() == -1\n"
                    "for x in [50, 30, 70, 20, 40, 60, 80]:\n"
                    "    assert solution.InsertNode(x) is True\n"
                    "assert solution.RootPointer == 0 and solution.FreeNode == 7\n"
                ),
            },
            {
                "name": "Recursive PostOrder & CountNodes",
                "marks": 11,
                "script": (
                    "import inspect, solution\n"
                    "assert 'CountNodes(' in inspect.getsource(solution.CountNodes).split('def CountNodes', 1)[1]\n"
                    "assert solution.CountNodes(-1) == 0\n"
                    "for x in [50, 30, 70, 20, 40, 60, 80]:\n"
                    "    solution.InsertNode(x)\n"
                    "out = []\n"
                    "solution.PostOrder(solution.RootPointer, out)\n"
                    "assert out == [20, 40, 30, 60, 80, 70, 50]\n"
                    "assert solution.CountNodes(solution.RootPointer) == 7\n"
                ),
            },
        ],
    },
    {
        "id": "mock-q3",
        "topicId": "exam-technique",
        "title": "Mock Exam Q3: Library OOP Polymorphism & File I/O",
        "difficulty": "Exam Standard",
        "marks": 25,
        "isMockExam": True,
        "mockPaperOrder": 3,
        "prompt": (
            "### Mock Paper 4 — Question 3 [25 Marks]\n"
            "`Catalogue.txt` lists items in CSV format: `Type,Title,BaseFee,Extra` (where `Type` is `Book` or `Magazine`).\n\n"
            "**(a)** Define `class LibraryItem` with private `__Title` (string) and `__BaseFee` (float), getters `GetTitle()`, `GetBaseFee()`, "
            "and method `GetLoanFee(Days)` returning `__BaseFee * Days`. `[7]`\n\n"
            "**(b)** Define `Book(LibraryItem)` adding private `__Author` and overriding `GetLoanFee(Days)` so days beyond `7` incur an extra `0.5` per overdue day: "
            "`BaseFee * Days + max(0, Days - 7) * 0.5`. Define `Magazine(LibraryItem)` adding private `__Issue` (int) and overriding `GetLoanFee(Days)` to flat `BaseFee` (ignore `Days`). `[9]`\n\n"
            "**(c)** Write `LoadCatalogue(Filename=\"Catalogue.txt\")` returning mixed `Book`/`Magazine` objects (handling `FileNotFoundError`), "
            "and `ExportFees(Items, Days, OutFile=\"Fees.txt\")` writing `Title:fee` (formatted to 2 decimal places) to `OutFile`. `[9]`"
        ),
        "files": {
            "Catalogue.txt": (
                "Book,Algorithms Unlocked,1.50,Cormen\n"
                "Magazine,Byte Monthly,3.00,42\n"
                "Book,Python Crash Course,1.20,Matthes\n"
            )
        },
        "defaultStdin": "",
        "starterCode": (
            "class LibraryItem:\n"
            "    def __init__(self, Title, BaseFee):\n"
            "        pass\n"
            "    def GetTitle(self): pass\n"
            "    def GetBaseFee(self): pass\n"
            "    def GetLoanFee(self, Days): pass\n\n"
            "class Book(LibraryItem):\n"
            "    def __init__(self, Title, BaseFee, Author):\n"
            "        pass\n"
            "    def GetLoanFee(self, Days): pass\n\n"
            "class Magazine(LibraryItem):\n"
            "    def __init__(self, Title, BaseFee, Issue):\n"
            "        pass\n"
            "    def GetLoanFee(self, Days): pass\n\n"
            "def LoadCatalogue(Filename=\"Catalogue.txt\"):\n"
            "    pass\n\n"
            "def ExportFees(Items, Days, OutFile=\"Fees.txt\"):\n"
            "    pass\n"
        ),
        "hints": [
            "Call `super().__init__(Title, BaseFee)` inside both `Book` and `Magazine`.",
            "Access `__BaseFee` from subclasses via `self.GetBaseFee()`.",
            "Format to 2 decimal places with `f\"{item.GetTitle()}:{item.GetLoanFee(Days):.2f}\\n\"`.",
        ],
        "solutionCode": (
            "class LibraryItem:\n"
            "    def __init__(self, Title, BaseFee):\n"
            "        self.__Title = Title\n"
            "        self.__BaseFee = float(BaseFee)\n\n"
            "    def GetTitle(self): return self.__Title\n"
            "    def GetBaseFee(self): return self.__BaseFee\n"
            "    def GetLoanFee(self, Days):\n"
            "        return self.__BaseFee * Days\n\n"
            "class Book(LibraryItem):\n"
            "    def __init__(self, Title, BaseFee, Author):\n"
            "        super().__init__(Title, BaseFee)\n"
            "        self.__Author = Author\n\n"
            "    def GetLoanFee(self, Days):\n"
            "        Extra = max(0, Days - 7) * 0.5\n"
            "        return self.GetBaseFee() * Days + Extra\n\n"
            "class Magazine(LibraryItem):\n"
            "    def __init__(self, Title, BaseFee, Issue):\n"
            "        super().__init__(Title, BaseFee)\n"
            "        self.__Issue = int(Issue)\n\n"
            "    def GetLoanFee(self, Days):\n"
            "        return self.GetBaseFee()\n\n"
            "def LoadCatalogue(Filename=\"Catalogue.txt\"):\n"
            "    Items = []\n"
            "    try:\n"
            "        with open(Filename, \"r\") as f:\n"
            "            for Line in f:\n"
            "                Line = Line.strip()\n"
            "                if not Line:\n"
            "                    continue\n"
            "                Kind, Title, Fee, Extra = [p.strip() for p in Line.split(\",\")]\n"
            "                if Kind == \"Book\":\n"
            "                    Items.append(Book(Title, float(Fee), Extra))\n"
            "                elif Kind == \"Magazine\":\n"
            "                    Items.append(Magazine(Title, float(Fee), int(Extra)))\n"
            "    except FileNotFoundError:\n"
            "        print(\"Catalogue not found.\")\n"
            "    return Items\n\n"
            "def ExportFees(Items, Days, OutFile=\"Fees.txt\"):\n"
            "    with open(OutFile, \"w\") as f:\n"
            "        for item in Items:\n"
            "            f.write(f\"{item.GetTitle()}:{item.GetLoanFee(Days):.2f}\\n\")\n"
        ),
        "markScheme": [
            "[7] `LibraryItem` private fields, getters, and base `GetLoanFee`",
            "[9] `Book` and `Magazine` call `super().__init__`, store private fields, and override `GetLoanFee` polymorphically",
            "[5] `LoadCatalogue` parses CSV and instantiates subclasses with `FileNotFoundError` handling",
            "[4] `ExportFees` calls polymorphic `GetLoanFee` and formats output to 2 decimal places",
        ],
        "tests": [
            {
                "name": "LibraryItem, Book, and Magazine polymorphism & encapsulation",
                "marks": 16,
                "script": (
                    "import solution\n"
                    "base = solution.LibraryItem('Generic', 2.0)\n"
                    "assert hasattr(base, '_LibraryItem__Title') and abs(base.GetLoanFee(3) - 6.0) < 1e-6\n"
                    "bk = solution.Book('CLRS', 1.5, 'Cormen')\n"
                    "mg = solution.Magazine('Byte', 3.0, 42)\n"
                    "assert isinstance(bk, solution.LibraryItem) and isinstance(mg, solution.LibraryItem)\n"
                    "assert abs(bk.GetLoanFee(5) - 7.5) < 1e-6\n"
                    "assert abs(bk.GetLoanFee(10) - 16.5) < 1e-6\n"
                    "assert abs(mg.GetLoanFee(10) - 3.0) < 1e-6\n"
                ),
            },
            {
                "name": "LoadCatalogue & ExportFees file persistence",
                "marks": 9,
                "script": (
                    "import solution\n"
                    "items = solution.LoadCatalogue('Catalogue.txt')\n"
                    "assert len(items) == 3\n"
                    "assert isinstance(items[0], solution.Book) and isinstance(items[1], solution.Magazine)\n"
                    "solution.ExportFees(items, 10, 'Fees.txt')\n"
                    "with open('Fees.txt') as f:\n"
                    "    lines = [l.strip() for l in f if l.strip()]\n"
                    "assert lines == ['Algorithms Unlocked:16.50', 'Byte Monthly:3.00', 'Python Crash Course:13.50']\n"
                    "assert solution.LoadCatalogue('Nope.txt') == []\n"
                ),
            },
        ],
    },
]
