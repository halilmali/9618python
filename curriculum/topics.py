"""Comprehensive Cambridge 9618 A Level Computer Science (Paper 4) topic lessons."""

TOPICS = [
    {
        "id": "foundations",
        "code": "Bridge 11–14",
        "title": "Paper 4 Python Foundations & Pseudocode Bridge",
        "subtitle": "Translating Cambridge pseudocode into exam-ready Python 3",
        "examWeight": "Assessed in every Paper 4 question",
        "estimatedMinutes": 25,
        "learningObjectives": [
            "Translate Cambridge 1-based / fixed-size 1D and 2D array declarations into Python lists",
            "Write Paper 4 declaration comments (# DECLARE ...) required by mark schemes",
            "Convert CASE OF, REPEAT...UNTIL, and BYREF parameters accurately to Python",
            "Represent custom RECORD types using Python classes and manipulate strings cleanly",
        ],
        "sections": [
            {
                "heading": "1. Fixed-Size Arrays & Declaration Comments",
                "body": (
                    "In Cambridge 9618 Paper 4, mark schemes often award a mark specifically for declaring "
                    "arrays with the correct size and data type — even though Python lists are dynamic. "
                    "Always add a `# DECLARE` comment matching the pseudocode identifier and initialise the list "
                    "to the required size (`[0] * 10`, `[\"\"] * 10`, or `[None] * 10`)."
                ),
                "pseudocode": (
                    "DECLARE Scores : ARRAY[0:9] OF INTEGER\n"
                    "DECLARE Grid : ARRAY[0:4, 0:3] OF STRING"
                ),
                "python": (
                    "# DECLARE Scores : ARRAY[0:9] OF INTEGER\n"
                    "Scores = [0 for _ in range(10)]\n\n"
                    "# DECLARE Grid : ARRAY[0:4, 0:3] OF STRING\n"
                    "# Warning: NEVER use [[\"\"] * 4] * 5 (all rows alias the same list!)\n"
                    "Grid = [[\"\" for _ in range(4)] for _ in range(5)]"
                ),
                "examinerTip": (
                    "Never create a 2D array with `[[0] * cols] * rows`! That duplicates row references, so "
                    "modifying `Grid[0][1]` silently modifies every row. Always use a list comprehension."
                ),
            },
            {
                "heading": "2. Control Flow: REPEAT...UNTIL, CASE OF & BYREF",
                "body": (
                    "Python has no `REPEAT...UNTIL` loop. Emulate it with `while True:` and an `if condition: break` "
                    "at the bottom so the loop body always executes at least once. For `CASE OF`, use `if / elif / else` "
                    "(or `match / case` in Python 3.10+). For `BYREF` parameters (where a procedure modifies a caller's "
                    "primitive variable or pointer), return the updated values as a tuple or mutate an object/list."
                ),
                "pseudocode": (
                    "REPEAT\n"
                    "    INPUT Choice\n"
                    "UNTIL Choice >= 1 AND Choice <= 5\n\n"
                    "PROCEDURE Increment(BYREF Count : INTEGER)\n"
                    "    Count <- Count + 1\n"
                    "ENDPROCEDURE"
                ),
                "python": (
                    "while True:\n"
                    "    Choice = int(input(\"Enter choice (1-5): \"))\n"
                    "    if 1 <= Choice <= 5:\n"
                    "        break\n\n"
                    "# Simulating BYREF for immutable ints by returning the updated value\n"
                    "def Increment(Count):\n"
                    "    Count = Count + 1\n"
                    "    return Count\n\n"
                    "# Or declare global when Paper 4 explicitly specifies global pointers:\n"
                    "# global HeadPointer, TailPointer"
                ),
                "examinerTip": (
                    "If a Paper 4 question asks you to pass a pointer or variable `BYREF` in Python, either "
                    "return the updated value (`HeadPointer = Enqueue(..., HeadPointer)`) or use `global` when "
                    "the question uses global variables."
                ),
            },
            {
                "heading": "3. Records & String Functions (MID, LEFT, RIGHT)",
                "body": (
                    "Cambridge pseudocode uses `TYPE ... ENDTYPE` for records and 1-based string functions like "
                    "`MID(S, Start, Len)`, `LEFT(S, N)`, `RIGHT(S, N)`, and `LENGTH(S)`. In Python, implement a record "
                    "as a `class` with `__init__`, and translate string functions using 0-based slicing."
                ),
                "pseudocode": (
                    "TYPE StudentRecord\n"
                    "    DECLARE Name : STRING\n"
                    "    DECLARE Mark : INTEGER\n"
                    "ENDTYPE\n"
                    "Code <- MID(FullID, 2, 3)  // 3 chars starting at 1-based pos 2"
                ),
                "python": (
                    "class StudentRecord:\n"
                    "    def __init__(self, Name=\"\", Mark=0):\n"
                    "        # DECLARE Name : STRING\n"
                    "        # DECLARE Mark : INTEGER\n"
                    "        self.Name = Name\n"
                    "        self.Mark = Mark\n\n"
                    "# Pseudocode MID(FullID, 2, 3) -> Python 0-based slice [1:4]\n"
                    "FullID = \"S1045\"\n"
                    "Code = FullID[1:4]   # \"104\"\n"
                    "Left2 = FullID[:2]   # LEFT(FullID, 2)\n"
                    "Right2 = FullID[-2:] # RIGHT(FullID, 2)\n"
                    "Length = len(FullID) # LENGTH(FullID)"
                ),
                "examinerTip": (
                    "Watch the 1-based vs 0-based trap! In Cambridge pseudocode, `MID(Text, 1, 3)` starts at index 1 "
                    "(first character), which is `Text[0:3]` in Python."
                ),
            },
        ],
    },
    {
        "id": "searching-sorting",
        "code": "Syllabus 19.1",
        "title": "Searching & Sorting Algorithms",
        "subtitle": "Linear Search, Binary Search, Bubble Sort, and Insertion Sort",
        "examWeight": "High frequency (~10–18 marks)",
        "estimatedMinutes": 35,
        "learningObjectives": [
            "Implement Linear Search on 1D arrays and arrays of objects/records",
            "Write both iterative and recursive Binary Search using integer division (// 2)",
            "Code an optimised Bubble Sort with a Swapped boolean flag",
            "Implement Insertion Sort cleanly (especially for sorting arrays of objects by a key)",
        ],
        "sections": [
            {
                "heading": "1. Linear Search & Binary Search",
                "body": (
                    "**Linear Search** works on *unsorted* arrays by checking each element sequentially (`O(n)`). "
                    "**Binary Search** requires a *sorted* array (`O(log n)`): compare the target with `Mid = (Low + High) // 2`, "
                    "and discard half of the search space each iteration until `Found` or `Low > High`."
                ),
                "pseudocode": (
                    "FUNCTION BinarySearch(Arr : ARRAY, Target : INTEGER) RETURNS INTEGER\n"
                    "    Low <- 0\n"
                    "    High <- LENGTH(Arr) - 1\n"
                    "    WHILE Low <= High DO\n"
                    "        Mid <- (Low + High) DIV 2\n"
                    "        IF Arr[Mid] = Target THEN\n"
                    "            RETURN Mid\n"
                    "        ELSEIF Arr[Mid] < Target THEN\n"
                    "            Low <- Mid + 1\n"
                    "        ELSE\n"
                    "            High <- Mid - 1\n"
                    "        ENDIF\n"
                    "    ENDWHILE\n"
                    "    RETURN -1\n"
                    "ENDFUNCTION"
                ),
                "python": (
                    "def BinarySearch(Arr, Target):\n"
                    "    Low = 0\n"
                    "    High = len(Arr) - 1\n"
                    "    while Low <= High:\n"
                    "        Mid = (Low + High) // 2\n"
                    "        if Arr[Mid] == Target:\n"
                    "            return Mid\n"
                    "        elif Arr[Mid] < Target:\n"
                    "            Low = Mid + 1\n"
                    "        else:\n"
                    "            High = Mid - 1\n"
                    "    return -1"
                ),
                "examinerTip": (
                    "Always use `//` (floor division), never `/`! In Python, `(0 + 5) / 2` gives `2.5` (a float), "
                    "which causes a `TypeError` when indexing a list."
                ),
            },
            {
                "heading": "2. Optimised Bubble Sort",
                "body": (
                    "Bubble Sort repeatedly compares adjacent elements and swaps them if out of order. "
                    "The Cambridge standard optimisation uses a `Swapped` flag to stop early if a full pass makes "
                    "zero swaps, and shrinks the inner loop boundary `Boundary` by 1 after each pass."
                ),
                "pseudocode": (
                    "PROCEDURE BubbleSort(BYREF Arr : ARRAY)\n"
                    "    Boundary <- LENGTH(Arr) - 1\n"
                    "    REPEAT\n"
                    "        Swapped <- FALSE\n"
                    "        FOR i <- 0 TO Boundary - 1\n"
                    "            IF Arr[i] > Arr[i + 1] THEN\n"
                    "                Temp <- Arr[i]\n"
                    "                Arr[i] <- Arr[i + 1]\n"
                    "                Arr[i + 1] <- Temp\n"
                    "                Swapped <- TRUE\n"
                    "            ENDIF\n"
                    "        NEXT i\n"
                    "        Boundary <- Boundary - 1\n"
                    "    UNTIL NOT Swapped OR Boundary = 0\n"
                    "ENDPROCEDURE"
                ),
                "python": (
                    "def BubbleSort(Arr):\n"
                    "    Boundary = len(Arr) - 1\n"
                    "    Swapped = True\n"
                    "    while Swapped and Boundary > 0:\n"
                    "        Swapped = False\n"
                    "        for i in range(Boundary):\n"
                    "            if Arr[i] > Arr[i + 1]:\n"
                    "                Arr[i], Arr[i + 1] = Arr[i + 1], Arr[i]\n"
                    "                Swapped = True\n"
                    "        Boundary -= 1"
                ),
                "examinerTip": (
                    "When sorting an array of objects (e.g. `Players[i].GetScore()`), compare the key attribute "
                    "but swap the **entire objects** `Players[i], Players[i + 1] = Players[i + 1], Players[i]` — not just the scores!"
                ),
            },
            {
                "heading": "3. Insertion Sort",
                "body": (
                    "Insertion Sort builds a sorted prefix from index `0` upwards. For each `i` from `1` to `N - 1`, "
                    "save `Key = Arr[i]`, shift larger elements in the sorted prefix one position right (`Arr[j + 1] = Arr[j]`), "
                    "and place `Key` into `Arr[j + 1]`. Paper 4 tests Insertion Sort on numbers, strings, and objects!"
                ),
                "pseudocode": (
                    "PROCEDURE InsertionSort(BYREF Arr : ARRAY)\n"
                    "    FOR i <- 1 TO LENGTH(Arr) - 1\n"
                    "        Key <- Arr[i]\n"
                    "        j <- i - 1\n"
                    "        WHILE j >= 0 AND Arr[j] > Key DO\n"
                    "            Arr[j + 1] <- Arr[j]\n"
                    "            j <- j - 1\n"
                    "        ENDWHILE\n"
                    "        Arr[j + 1] <- Key\n"
                    "    NEXT i\n"
                    "ENDPROCEDURE"
                ),
                "python": (
                    "def InsertionSort(Arr):\n"
                    "    for i in range(1, len(Arr)):\n"
                    "        Key = Arr[i]\n"
                    "        j = i - 1\n"
                    "        while j >= 0 and Arr[j] > Key:\n"
                    "            Arr[j + 1] = Arr[j]\n"
                    "            j -= 1\n"
                    "        Arr[j + 1] = Key"
                ),
                "examinerTip": (
                    "Order of conditions in the `while` loop matters: always write `j >= 0 and Arr[j] > Key` "
                    "(never put `Arr[j]` first, otherwise when `j == -1` it reads `Arr[-1]` in Python — a notorious Python bug!)."
                ),
            },
        ],
    },
    {
        "id": "linear-adts",
        "code": "Syllabus 19.1",
        "title": "Linear ADTs: Stacks, Queues & Linked Lists",
        "subtitle": "Fixed-size array + pointer implementations expected in Paper 4",
        "examWeight": "Core Paper 4 staple (12–20 marks)",
        "estimatedMinutes": 45,
        "learningObjectives": [
            "Implement a bounded Stack (LIFO) with TopPointer, Push, and Pop checks",
            "Implement a Circular Queue (FIFO) using modular arithmetic and NumberItems",
            "Build a Linked List using an array of Node objects with StartPointer and EmptyList/FreeList",
            "Insert, delete, search, and output nodes cleanly without breaking pointers",
        ],
        "sections": [
            {
                "heading": "1. Stack (LIFO) with Fixed Array",
                "body": (
                    "Cambridge Paper 4 rarely asks you to use Python's `.append()` / `.pop()` shortcuts alone; "
                    "it expects a **fixed-size array** and a **`TopPointer`** (initialised to `-1` or `0` depending on the question). "
                    "Convention: if `TopPointer = -1` (empty), `Push` checks `TopPointer == MaxSize - 1` (overflow), "
                    "increments `TopPointer`, then writes `Stack[TopPointer] = Value`."
                ),
                "pseudocode": (
                    "DECLARE StackData : ARRAY[0:9] OF INTEGER\n"
                    "DECLARE StackPointer : INTEGER\n"
                    "StackPointer <- 0 // points to next free slot\n\n"
                    "FUNCTION Push(Value : INTEGER) RETURNS BOOLEAN\n"
                    "    IF StackPointer = 10 THEN\n"
                    "        RETURN FALSE\n"
                    "    ELSE\n"
                    "        StackData[StackPointer] <- Value\n"
                    "        StackPointer <- StackPointer + 1\n"
                    "        RETURN TRUE\n"
                    "    ENDIF\n"
                    "ENDFUNCTION"
                ),
                "python": (
                    "StackData = [0] * 10\n"
                    "StackPointer = 0  # Next free position (0..10)\n\n"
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
                    "        return -1  # Underflow sentinel\n"
                    "    StackPointer -= 1\n"
                    "    return StackData[StackPointer]"
                ),
                "examinerTip": (
                    "Check carefully whether the question defines `StackPointer` as pointing to the **top item** "
                    "(initialised to `-1`) or the **next free slot** (initialised to `0`). Both appear in past papers!"
                ),
            },
            {
                "heading": "2. Circular Queue (FIFO)",
                "body": (
                    "A linear queue wastes front slots as items are dequeued. A **Circular Queue** wraps `HeadPointer` "
                    "and `TailPointer` around using `(Pointer + 1) % MaxSize`. Tracking `NumberItems` avoids ambiguity "
                    "between an empty queue (`NumberItems == 0`) and a full queue (`NumberItems == MaxSize`)."
                ),
                "pseudocode": (
                    "PROCEDURE Enqueue(Item : STRING)\n"
                    "    IF NumberItems = MaxSize THEN\n"
                    "        OUTPUT \"Queue is full\"\n"
                    "    ELSE\n"
                    "        Queue[TailPointer] <- Item\n"
                    "        TailPointer <- (TailPointer + 1) MOD MaxSize\n"
                    "        NumberItems <- NumberItems + 1\n"
                    "    ENDIF\n"
                    "ENDPROCEDURE"
                ),
                "python": (
                    "MaxSize = 5\n"
                    "Queue = [\"\"] * MaxSize\n"
                    "HeadPointer = 0\n"
                    "TailPointer = 0\n"
                    "NumberItems = 0\n\n"
                    "def Enqueue(Item):\n"
                    "    global TailPointer, NumberItems\n"
                    "    if NumberItems == MaxSize:\n"
                    "        return False\n"
                    "    Queue[TailPointer] = Item\n"
                    "    TailPointer = (TailPointer + 1) % MaxSize\n"
                    "    NumberItems += 1\n"
                    "    return True\n\n"
                    "def Dequeue():\n"
                    "    global HeadPointer, NumberItems\n"
                    "    if NumberItems == 0:\n"
                    "        return \"Empty\"\n"
                    "    Item = Queue[HeadPointer]\n"
                    "    HeadPointer = (HeadPointer + 1) % MaxSize\n"
                    "    NumberItems -= 1\n"
                    "    return Item"
                ),
                "examinerTip": (
                    "Using `(TailPointer + 1) % MaxSize` (or `if TailPointer >= MaxSize: TailPointer = 0`) is essential "
                    "for full circular wrap-around marks."
                ),
            },
            {
                "heading": "3. Linked List (Array of Node Records)",
                "body": (
                    "In 9618 Paper 4, a Linked List is almost always represented as a **1D array of `Node` objects/records**, "
                    "where each `Node` has `Data` and `NextNode` (an integer index, with `-1` meaning null pointer). "
                    "Two pointers track the lists: `StartPointer` (head of active data) and `EmptyList` (head of free nodes)."
                ),
                "pseudocode": (
                    "TYPE Node\n"
                    "    DECLARE Data : INTEGER\n"
                    "    DECLARE NextNode : INTEGER\n"
                    "ENDTYPE\n"
                    "// Initial free list: index 0 -> 1 -> 2 -> ... -> -1"
                ),
                "python": (
                    "class Node:\n"
                    "    def __init__(self, Data=0, NextNode=-1):\n"
                    "        self.Data = Data\n"
                    "        self.NextNode = NextNode\n\n"
                    "LinkedList = [Node(0, i + 1) for i in range(9)] + [Node(0, -1)]\n"
                    "StartPointer = -1\n"
                    "EmptyList = 0\n\n"
                    "def InsertFront(Value):\n"
                    "    global StartPointer, EmptyList\n"
                    "    if EmptyList == -1:\n"
                    "        return False  # List is full\n"
                    "    NewNodePtr = EmptyList\n"
                    "    EmptyList = LinkedList[EmptyList].NextNode\n"
                    "    LinkedList[NewNodePtr].Data = Value\n"
                    "    LinkedList[NewNodePtr].NextNode = StartPointer\n"
                    "    StartPointer = NewNodePtr\n"
                    "    return True"
                ),
                "examinerTip": (
                    "When deleting a node from an array-based Linked List, remember BOTH steps: (1) bypass it in the "
                    "active chain (`Previous.NextNode = Current.NextNode`), AND (2) return the freed index to `EmptyList`!"
                ),
            },
        ],
    },
    {
        "id": "nonlinear-adts",
        "code": "Syllabus 19.1",
        "title": "Binary Trees & Hash Tables",
        "subtitle": "BST insertion, recursive traversals, and open-address hashing",
        "examWeight": "Frequent high-mark Paper 4 topic (10–16 marks)",
        "estimatedMinutes": 40,
        "learningObjectives": [
            "Represent a Binary Search Tree using a 2D array or array of TreeNode objects",
            "Insert new nodes iteratively or recursively into a BST",
            "Write Pre-order, In-order, and Post-order recursive traversals",
            "Implement a Hash Table with modulo hashing and linear probing collision resolution",
        ],
        "sections": [
            {
                "heading": "1. Binary Search Tree (2D Array & Node Array)",
                "body": (
                    "Cambridge 9618 commonly models a Binary Search Tree with a `2D array` of `[LeftPointer, Data, RightPointer]` "
                    "or an array of `TreeNode` objects (`LeftPointer`, `Data`, `RightPointer`), plus `RootPointer` (initially `-1`) "
                    "and `FreeNode` (initially `0`). Left child values are `<` node data; right child values are `>=` (or `>`)."
                ),
                "pseudocode": (
                    "PROCEDURE InOrder(RootIndex : INTEGER)\n"
                    "    IF Tree[RootIndex, 0] <> -1 THEN\n"
                    "        CALL InOrder(Tree[RootIndex, 0])\n"
                    "    ENDIF\n"
                    "    OUTPUT Tree[RootIndex, 1]\n"
                    "    IF Tree[RootIndex, 2] <> -1 THEN\n"
                    "        CALL InOrder(Tree[RootIndex, 2])\n"
                    "    ENDIF\n"
                    "ENDPROCEDURE"
                ),
                "python": (
                    "# Each entry: [LeftPointer, Data, RightPointer]\n"
                    "ArrayNodes = [[-1, 0, -1] for _ in range(20)]\n"
                    "RootPointer = -1\n"
                    "FreeNode = 0\n\n"
                    "def InOrder(RootIndex):\n"
                    "    if RootIndex == -1:\n"
                    "        return\n"
                    "    if ArrayNodes[RootIndex][0] != -1:\n"
                    "        InOrder(ArrayNodes[RootIndex][0])\n"
                    "    print(ArrayNodes[RootIndex][1])\n"
                    "    if ArrayNodes[RootIndex][2] != -1:\n"
                    "        InOrder(ArrayNodes[RootIndex][2])"
                ),
                "examinerTip": (
                    "Memorise the traversal orders: **Pre-order** = Root, Left, Right; **In-order** = Left, Root, Right "
                    "(outputs BST keys in ascending sorted order!); **Post-order** = Left, Right, Root."
                ),
            },
            {
                "heading": "2. Hash Tables & Linear Probing",
                "body": (
                    "A Hash Table maps a key directly to an index using a **hash function** (commonly `Key % TableSize`). "
                    "If two keys hash to the same slot (**collision**), **linear probing** scans forward `(Index + 1) % TableSize` "
                    "until an empty slot (`None` or `-1`) is found or we wrap back to the start index (table full)."
                ),
                "pseudocode": (
                    "FUNCTION Hash(Key : INTEGER) RETURNS INTEGER\n"
                    "    RETURN Key MOD 10\n"
                    "ENDFUNCTION"
                ),
                "python": (
                    "TableSize = 10\n"
                    "HashTable = [None] * TableSize\n\n"
                    "def HashKey(Key):\n"
                    "    return Key % TableSize\n\n"
                    "def InsertHash(RecordKey):\n"
                    "    Index = HashKey(RecordKey)\n"
                    "    Start = Index\n"
                    "    while HashTable[Index] is not None:\n"
                    "        Index = (Index + 1) % TableSize\n"
                    "        if Index == Start:\n"
                    "            return False  # Table full\n"
                    "    HashTable[Index] = RecordKey\n"
                    "    return True"
                ),
                "examinerTip": (
                    "When searching in a linear-probed hash table, stop if you hit an empty slot (`None`), find the key, "
                    "OR return to the starting index after checking all slots."
                ),
            },
        ],
    },
    {
        "id": "recursion",
        "code": "Syllabus 19.2",
        "title": "Recursion & Call Stack Tracing",
        "subtitle": "Base cases, recursive steps, stack frames, and iteration comparison",
        "examWeight": "Guaranteed in Paper 3/4 (~6–12 marks)",
        "estimatedMinutes": 30,
        "learningObjectives": [
            "Identify and write clear base cases (stopping conditions) and recursive cases",
            "Trace recursive functions step-by-step including winding and unwinding",
            "Implement recursive Binary Search and recursive calculations",
            "Compare recursion vs iteration (stack memory overhead vs code clarity)",
        ],
        "sections": [
            {
                "heading": "1. Anatomy of a Recursive Function",
                "body": (
                    "Every valid recursive subroutine needs: (1) one or more **base cases** that return directly without "
                    "recursing, (2) a **general (recursive) case** that calls itself with a smaller/simpler argument moving "
                    "toward the base case. Without a reachable base case, Python raises `RecursionError` (stack overflow)."
                ),
                "pseudocode": (
                    "FUNCTION Unknown(X, Y : INTEGER) RETURNS INTEGER\n"
                    "    IF X < Y THEN\n"
                    "        OUTPUT X + Y\n"
                    "        RETURN Unknown(X + 1, Y) * 2\n"
                    "    ELSEIF X = Y THEN\n"
                    "        RETURN 1\n"
                    "    ELSE\n"
                    "        OUTPUT X + Y\n"
                    "        RETURN Unknown(X - 1, Y) DIV 2\n"
                    "    ENDIF\n"
                    "ENDFUNCTION"
                ),
                "python": (
                    "def Unknown(X, Y):\n"
                    "    if X < Y:\n"
                    "        print(X + Y)\n"
                    "        return Unknown(X + 1, Y) * 2\n"
                    "    elif X == Y:\n"
                    "        return 1\n"
                    "    else:\n"
                    "        print(X + Y)\n"
                    "        return Unknown(X - 1, Y) // 2"
                ),
                "examinerTip": (
                    "Notice in `Unknown(10, 15)` above: `print(X + Y)` runs *while winding* (before the recursive call), "
                    "whereas `* 2` happens *while unwinding* (after the recursive call returns). Past Paper 4 questions love this exact pattern!"
                ),
            },
            {
                "heading": "2. Recursive Binary Search & Recursion vs Iteration",
                "body": (
                    "**Recursive Binary Search** passes updated `Low` or `High` bounds as parameters. "
                    "When asked to convert recursion to iteration (or compare them): recursion uses **more stack memory** "
                    "(one activation record / stack frame per active call) and risks stack overflow on deep inputs, while "
                    "iteration uses `O(1)` frame memory and avoids function-call overhead."
                ),
                "pseudocode": (
                    "FUNCTION RecursiveBinarySearch(Arr : ARRAY, Low, High, Target : INTEGER) RETURNS INTEGER\n"
                    "    IF Low > High THEN RETURN -1 ENDIF\n"
                    "    Mid <- (Low + High) DIV 2\n"
                    "    IF Arr[Mid] = Target THEN RETURN Mid ENDIF\n"
                    "    IF Arr[Mid] > Target THEN\n"
                    "        RETURN RecursiveBinarySearch(Arr, Low, Mid - 1, Target)\n"
                    "    ELSE\n"
                    "        RETURN RecursiveBinarySearch(Arr, Mid + 1, High, Target)\n"
                    "    ENDIF\n"
                    "ENDFUNCTION"
                ),
                "python": (
                    "def RecursiveBinarySearch(Arr, Low, High, Target):\n"
                    "    if Low > High:\n"
                    "        return -1\n"
                    "    Mid = (Low + High) // 2\n"
                    "    if Arr[Mid] == Target:\n"
                    "        return Mid\n"
                    "    elif Arr[Mid] > Target:\n"
                    "        return RecursiveBinarySearch(Arr, Low, Mid - 1, Target)\n"
                    "    else:\n"
                    "        return RecursiveBinarySearch(Arr, Mid + 1, High, Target)"
                ),
                "examinerTip": (
                    "Never forget the `return` keyword before the recursive call! Writing `RecursiveBinarySearch(...)` "
                    "without `return` causes the function to return `None`."
                ),
            },
        ],
    },
    {
        "id": "oop",
        "code": "Syllabus 20.1",
        "title": "Object-Oriented Programming (OOP)",
        "subtitle": "Classes, encapsulation, getters/setters, inheritance & polymorphism",
        "examWeight": "Heaviest Paper 4 section (20–30 marks)",
        "estimatedMinutes": 45,
        "learningObjectives": [
            "Define classes with __init__ constructors and private attributes (self.__Name)",
            "Write public Getter (accessor) and Setter (mutator) methods with validation",
            "Implement Inheritance using super().__init__(...) and method overriding",
            "Use Polymorphism and Containment (arrays of objects) cleanly",
        ],
        "sections": [
            {
                "heading": "1. Encapsulation: Private Attributes, Getters & Setters",
                "body": (
                    "Cambridge 9618 explicitly requires **private attributes** (`self.__AttrName` in Python, with double "
                    "underscore name-mangling) AND `# DECLARE PRIVATE ...` comments inside `__init__`. "
                    "External code must access private data through public `Get...()` and `Set...()` methods."
                ),
                "pseudocode": (
                    "CLASS TreasureChest\n"
                    "    PRIVATE Question : STRING\n"
                    "    PRIVATE Answer : INTEGER\n"
                    "    PRIVATE Points : INTEGER\n"
                    "    PUBLIC PROCEDURE NEW(Q : STRING, A : INTEGER, P : INTEGER)\n"
                    "        Question <- Q\n"
                    "        Answer <- A\n"
                    "        Points <- P\n"
                    "    ENDPROCEDURE\n"
                    "    PUBLIC FUNCTION GetQuestion() RETURNS STRING\n"
                    "        RETURN Question\n"
                    "    ENDFUNCTION\n"
                    "ENDCLASS"
                ),
                "python": (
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
                    "        elif Attempts in (3, 4):\n"
                    "            return self.__Points // 4\n"
                    "        return 0"
                ),
                "examinerTip": (
                    "Use exact method names and parameter order from the question prompt! Cambridge mark schemes "
                    "award marks for `self.__Attribute` (double underscore) + `# PRIVATE` comment + exact getter/setter names."
                ),
            },
            {
                "heading": "2. Inheritance, super() & Polymorphism",
                "body": (
                    "When a subclass extends a superclass (`class MagicCharacter(Character):`), call "
                    "`super().__init__(...)` to initialise inherited private attributes. **Polymorphism** occurs when "
                    "subclasses **override** a method from the parent class (e.g., `Move()` or `Learn()`) so calling the same "
                    "method on objects stored in one array dispatches to each object's own specialised implementation."
                ),
                "pseudocode": (
                    "CLASS Character\n"
                    "    PRIVATE Name : STRING\n"
                    "    PRIVATE XPosition : INTEGER\n"
                    "    PUBLIC PROCEDURE Move(Direction : STRING)\n"
                    "        ...\n"
                    "    ENDPROCEDURE\n"
                    "ENDCLASS\n\n"
                    "CLASS BikeCharacter INHERITS Character\n"
                    "    PUBLIC PROCEDURE Move(Direction : STRING)\n"
                    "        SUPER.Move(Direction) // or overridden step size\n"
                    "    ENDPROCEDURE\n"
                    "ENDCLASS"
                ),
                "python": (
                    "class Character:\n"
                    "    def __init__(self, Name, XPosition, YPosition):\n"
                    "        self.__Name = Name\n"
                    "        self.__XPosition = XPosition\n"
                    "        self.__YPosition = YPosition\n\n"
                    "    def GetXPosition(self): return self.__XPosition\n"
                    "    def SetXPosition(self, Val): self.__XPosition = Val\n\n"
                    "    def Move(self, Direction):\n"
                    "        if Direction == \"right\":\n"
                    "            self.__XPosition += 10\n\n"
                    "class BikeCharacter(Character):\n"
                    "    def __init__(self, Name, XPosition, YPosition):\n"
                    "        super().__init__(Name, XPosition, YPosition)\n\n"
                    "    def Move(self, Direction):  # Polymorphic override\n"
                    "        if Direction == \"right\":\n"
                    "            self.SetXPosition(self.GetXPosition() + 20)"
                ),
                "examinerTip": (
                    "Because parent attributes use `self.__XPosition` (name-mangled to `_Character__XPosition`), a subclass "
                    "cannot access `self.__XPosition` directly! Always use the parent's `Get...()` and `Set...()` methods."
                ),
            },
        ],
    },
    {
        "id": "files-exceptions",
        "code": "Syllabus 20.2",
        "title": "File Processing & Exception Handling",
        "subtitle": "Text files, structured record parsing, binary/random access & try/except",
        "examWeight": "Appears in nearly every Paper 4 (~10–16 marks)",
        "estimatedMinutes": 35,
        "learningObjectives": [
            "Read and write text files cleanly using open/with open, .strip(), and .split()",
            "Parse multi-line record files (e.g. 2 or 3 lines per record) into objects or arrays",
            "Handle runtime errors robustly with try / except (FileNotFoundError, ValueError, EOF)",
            "Understand Serial, Sequential, and Random (Direct Access) binary files using pickle",
        ],
        "sections": [
            {
                "heading": "1. Reading & Writing Text Files with Exception Handling",
                "body": (
                    "Paper 4 data files (e.g. `HighScore.txt`, `TreasureChestData.txt`, `Animals.txt`) typically store "
                    "either one item per line, comma-separated fields, or **multi-line records** (e.g., line 1 = Question, "
                    "line 2 = Answer, line 3 = Points). Always strip trailing `\\n` with `.strip()`, wrap file opening in "
                    "`try ... except FileNotFoundError:`, and validate numeric conversions with `ValueError`."
                ),
                "pseudocode": (
                    "OPENFILE \"HighScore.txt\" FOR READ\n"
                    "WHILE NOT EOF(\"HighScore.txt\") DO\n"
                    "    READFILE \"HighScore.txt\", Line\n"
                    "ENDWHILE\n"
                    "CLOSEFILE \"HighScore.txt\""
                ),
                "python": (
                    "def ReadData(Filename):\n"
                    "    Records = []\n"
                    "    try:\n"
                    "        with open(Filename, \"r\") as File:\n"
                    "            while True:\n"
                    "                Name = File.readline()\n"
                    "                if Name == \"\":  # End of file\n"
                    "                    break\n"
                    "                Score = int(File.readline().strip())\n"
                    "                Records.append((Name.strip(), Score))\n"
                    "    except FileNotFoundError:\n"
                    "        print(\"Error: File not found.\")\n"
                    "    except ValueError:\n"
                    "        print(\"Error: Invalid numeric data in file.\")\n"
                    "    return Records"
                ),
                "examinerTip": (
                    "In a `while True:` `readline()` loop, check `if Line == \"\": break` BEFORE `.strip()`! A blank line inside "
                    "a file is `\"\\n\"`, whereas true End-Of-File returns an empty string `\"\"`."
                ),
            },
            {
                "heading": "2. File Organisations: Serial, Sequential & Random Access",
                "body": (
                    "**Serial file**: records appended in arrival order (`\"a\"`). **Sequential file**: records kept sorted by a "
                    "key field. **Random (direct access) file**: records placed at a byte offset calculated by hashing the key "
                    "so they can be read/written without scanning earlier records. In Python, fixed-length `struct`/bytes or "
                    "`pickle` (for object serialisation) is used."
                ),
                "pseudocode": (
                    "OPENFILE \"Records.dat\" FOR RANDOM\n"
                    "SEEK \"Records.dat\", HashAddress\n"
                    "PUTRECORD \"Records.dat\", NewCustomer"
                ),
                "python": (
                    "import struct\n\n"
                    "RECORD_FORMAT = \"i20s\"  # 4-byte int ID + 20-byte fixed name\n"
                    "RECORD_SIZE = struct.calcsize(RECORD_FORMAT)\n\n"
                    "def WriteRandomRecord(Filename, SlotIndex, RecID, Name):\n"
                    "    Packed = struct.pack(RECORD_FORMAT, RecID, Name.encode(\"utf-8\")[:20].ljust(20, b\" \"))\n"
                    "    with open(Filename, \"r+b\") as f:\n"
                    "        f.seek(SlotIndex * RECORD_SIZE)\n"
                    "        f.write(Packed)\n\n"
                    "def ReadRandomRecord(Filename, SlotIndex):\n"
                    "    with open(Filename, \"rb\") as f:\n"
                    "        f.seek(SlotIndex * RECORD_SIZE)\n"
                    "        RecID, RawName = struct.unpack(RECORD_FORMAT, f.read(RECORD_SIZE))\n"
                    "        return RecID, RawName.decode(\"utf-8\").strip()"
                ),
                "examinerTip": (
                    "Remember why Paper 4 uses `r+b` instead of `wb` when updating a random-access file: `wb` truncates "
                    "and wipes the entire existing file, whereas `r+b` opens an existing binary file for random read/write!"
                ),
            },
        ],
    },
    {
        "id": "exam-technique",
        "code": "Paper 4 Guide",
        "title": "Paper 4 Exam Technique & Evidence Document",
        "subtitle": "How to score 70+/75 on exam day and avoid common mark-loss traps",
        "examWeight": "Strategy for all 75 marks",
        "estimatedMinutes": 15,
        "learningObjectives": [
            "Structure your Evidence Document with complete code and clear test screenshots",
            "Follow exact identifier, parameter, and return-value specifications from the paper",
            "Select Normal, Boundary, and Erroneous test cases when prompted to test your program",
        ],
        "sections": [
            {
                "heading": "1. The Evidence Document Rule (Critical!)",
                "body": (
                    "Cambridge Paper 4 examiners ONLY mark what is pasted into your **Evidence Document** (`.doc`/`.docx`/`.pdf`), "
                    "NOT the `.py` files left on the exam computer. For every sub-question:\n"
                    "- Paste the **entire subroutine/class** requested (including comments & declarations).\n"
                    "- When asked to test your program, run it with the requested inputs and capture **readable console screenshots** "
                    "showing every input and output line clearly."
                ),
                "pseudocode": (
                    "Test Plan Checklist:\n"
                    "1. Normal data (valid typical input)\n"
                    "2. Boundary / Extreme data (min/max allowed, empty/full structure)\n"
                    "3. Erroneous / Abnormal data (wrong type, out-of-range, missing file)"
                ),
                "python": (
                    "# Good Paper 4 Habits:\n"
                    "# 1. Match exact names from the question (case-sensitive in Python!)\n"
                    "# 2. Keep # DECLARE comments for global/class variables\n"
                    "# 3. Validate user input with try/except + while loops\n"
                    "# 4. Never import third-party packages; stick to Python stdlib"
                ),
                "examinerTip": (
                    "Use the built-in **Evidence Document Exporter** inside our Mock Exam Simulator to practice generating "
                    "clean, examiner-ready code + test output evidence!"
                ),
            },
        ],
    },
]
