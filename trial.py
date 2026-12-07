# ==============================================================================
# PROJECT: CRICKET ANALYTICS AND MANAGEMENT SYSTEM FOR CHENNAI SUPER KINGS
# PHASE 1: CORE DATA HANDLING (LINEAR STRUCTURES - MASTER DASHBOARD)
# ==============================================================================
from collections import deque

# ------------------------------------------------------------------------------
# POINT 1: DATASET INPUT (CUSTOM SQUAD ROSTER LIST)
# ------------------------------------------------------------------------------
# ==============================================================================
# PHASE 1 - POINT 1: RAW DATA INPUT MATRIX (5-COLUMN DATASET REGISTRY)
# Layout: [Unique_ID, Player_Name, Team_Role, Season_Runs, Wickets_Taken]
# ==============================================================================
csk_raw_data = [
    ["7", "MS Dhoni", "Wicketkeeper", "168", "2"],
    ["31", "Ruturaj Gaikwad", "Batsman", "485", "1"],
    ["8", "Ravindra Jadeja", "All-Rounder", "210", "17"],
    ["25", "Shivam Dube", "All-Rounder", "325", "2"],
    ["90", "Matheesha Pathirana", "Bowler", "12", "19"],
    ["11", "Sanju Samson", "Wicketkeeper", "380", "0"],
    ["17", "Dewald Brevis", "Batsman", "145", "1"],
    ["5", "Akeal Hosein", "Bowler", "22", "9"]
]

# PHASE 4: Illustrative cricket practice drills for priority-first greedy scheduling.
# Layout: [Drill_ID, Drill_Name, Start_Time_Minutes, Finish_Time_Minutes]
phase4_practice_sessions = [
    ["S01", "Batting fundamentals", 9 * 60, 10 * 60],
    ["S02", "Fielding drills", 9 * 60 + 30, 10 * 60 + 30],
    ["S03", "Bowling accuracy", 10 * 60, 11 * 60],
    ["S04", "Strength and conditioning", 10 * 60 + 30, 11 * 60 + 30],
    ["S05", "Team strategy drill", 11 * 60, 12 * 60],
    ["S06", "Wicketkeeping drills", 11 * 60 + 30, 12 * 60 + 30],
    ["S07", "Power-hitting practice", 12 * 60, 13 * 60],
    ["S08", "Match-analysis drill", 13 * 60, 14 * 60]
]
phase4_practice_sessions_day_2 = [
    ["D2-01", "Fast bowling spell", 9 * 60, 12 * 60],
    ["D2-02", "Warm-up and mobility", 9 * 60 + 15, 10 * 60 + 15],
    ["D2-03", "Catching practice", 9 * 60 + 30, 10 * 60 + 30],
    ["D2-04", "Spin bowling drills", 10 * 60 + 15, 11 * 60 + 15],
    ["D2-05", "Batting nets", 10 * 60 + 30, 11 * 60 + 30],
    ["D2-06", "Field placement drills", 11 * 60 + 15, 12 * 60 + 15],
    ["D2-07", "Running between wickets", 11 * 60 + 30, 12 * 60 + 30],
    ["D2-08", "Team strategy drill", 13 * 60, 14 * 60]
]
phase4_practice_days = {
    "1": ("Practice Day 1", phase4_practice_sessions),
    "2": ("Practice Day 2", phase4_practice_sessions_day_2)
}


def select_priority_practice_drills(drills, priorities):
    """Greedily accepts highest-priority drills that do not overlap selected drills."""
    ranked_drills = sorted(
        enumerate(drills),
        key=lambda item: (-priorities[item[1][0]], item[1][3], item[0])
    )
    selected_drills = []
    decisions = []

    for _, drill in ranked_drills:
        conflicts = [
            selected for selected in selected_drills
            if drill[2] < selected[3] and drill[3] > selected[2]
        ]
        if conflicts:
            decisions.append((drill, False, conflicts))
        else:
            selected_drills.append(drill)
            decisions.append((drill, True, []))

    selected_drills.sort(key=lambda drill: (drill[2], drill[3]))
    return decisions, selected_drills


def format_session_time(minutes_after_midnight):
    return f"{minutes_after_midnight // 60:02d}:{minutes_after_midnight % 60:02d}"


roster_lookup = {row[1].lower(): row for row in csk_raw_data}
player_histories = {}


# ------------------------------------------------------------------------------
# POINT 2: LINKED LIST STRUCTURE (RECENT MATCH HISTORICAL FORM TRACKER)
# ------------------------------------------------------------------------------
class MatchNode:
    def __init__(self, runs):
        self.runs = runs
        self.next = None

class PlayerFormTracker:
    def __init__(self):
        self.head = None

    def append_new_score(self, runs):
        """Inserts a new match score at the tail end of the linked node chain."""
        new_node = MatchNode(runs)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node

    def fetch_history_string(self):
        """Traverses the sequential nodes to format the recent form trail string."""
        curr = self.head
        scores = []
        while curr:
            scores.append(str(curr.runs))
            curr = curr.next
        return " -> ".join(scores) if scores else "No match scores recorded yet"


    def get_most_frequent_score(self):
        """Public helper to trigger the recursive frequency count across nodes."""
        if not self.head:
            return "No match scores recorded yet"
        
        frequency_map = {}
        # Start our recursive traversal from the head node
        self._count_frequencies_recursive(self.head, frequency_map)
        
        # Find the score with the highest count in our dictionary
        frequent_score = max(frequency_map, key=frequency_map.get)
        highest_count = frequency_map[frequent_score]
        
        return f"{frequent_score} runs (scored {highest_count} times)"

    def _count_frequencies_recursive(self, node, frequency_map):
        """Core recursive function that climbs down the node chain box-by-box."""
        # Base Case: Stop if we hit the end of the linked list chain (None)
        if node is None:
            return
            
        # Process current node: update score counts in the dictionary cache
        if node.runs in frequency_map:
            frequency_map[node.runs] += 1
        else:
            frequency_map[node.runs] = 1
            
        # Recursive Step: Function calls itself to process the next box in line
        self._count_frequencies_recursive(node.next, frequency_map)


# ------------------------------------------------------------------------------
# POINT 3: STACK AND QUEUE OPERATIONS (LIVE MATCH ENGINE CONTROLLERS)
# ------------------------------------------------------------------------------
class LiveOverStack:
    def __init__(self, bowler_name):
        self.bowler = bowler_name
        self.ball_stack = []
        self.legal_balls = 0

    def push_delivery(self, outcome):
        if self.legal_balls >= 6:
            print(f"\n⚠️ Over finished for {self.bowler}.")
            return
        self.ball_stack.append(outcome)
        if outcome in ['WD', 'NB']:
            print(f"Delivery: Extra ({outcome}). Over count stays at ball {self.legal_balls}.")
        else:
            self.legal_balls += 1
            print(f"Ball {self.legal_balls}: {outcome} runs/event added.")

    def pop_delivery(self):
        if not self.ball_stack:
            print("\nNo deliveries in the stack to undo.")
            return None
        removed = self.ball_stack.pop()
        if removed not in ['WD', 'NB']:
            self.legal_balls -= 1
        print(f"↩️ Undo Action: Removed '{removed}'. Active Over State: {self.legal_balls}/6.")
        return removed


class CSKBattingDugoutQueue:
    def __init__(self):
        self.queue = []

    def enqueue_player(self, player_name):
        self.queue.append(player_name)
        print(f"  -> 🏏 {player_name} is padded up and added to dugout bench sequence.")

    def dequeue_player(self):
        if not self.queue:
            print("\n  -> 🚨 Dugout lineup queue is currently empty! No remaining batsmen.")
            return None
        next_man = self.queue.pop(0)
        print(f"\n💥 WICKET FALLS! {next_man} exits dugout queue and walks out onto the pitch.")
        return next_man


# ------------------------------------------------------------------------------
# POINT 4 & 5: STACK EXPRESSION APPLICATIONS (INFIX -> POSTFIX & EVALUATION)
# ------------------------------------------------------------------------------
class AdvancedFormulaParser:
    """
    1. Converts a formula from Infix to Postfix using an operator stack.
    2. Evaluates the resulting Postfix expression using an operand stack to run calculations.
    """
    @staticmethod
    def convert_infix_to_postfix(expression):
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2}
        operator_stack = []
        postfix_output = []
        tokens = expression.split()
        
        for token in tokens:
            if token.isalnum():
                postfix_output.append(token)
            elif token in precedence:
                while operator_stack and operator_stack[-1] in precedence and precedence[operator_stack[-1]] >= precedence[token]:
                    postfix_output.append(operator_stack.pop())
                operator_stack.append(token)
                
        while operator_stack:
            postfix_output.append(operator_stack.pop())
            
        return " ".join(postfix_output)

    @staticmethod
    def evaluate_postfix(postfix_expression, variable_values):
        """Uses a Stack structure to calculate the final numerical evaluation result."""
        eval_stack = []
        tokens = postfix_expression.split()
        
        for token in tokens:
            if token.isalnum() and not token.replace('.', '', 1).isdigit():
                eval_stack.append(variable_values[token])
            elif token.replace('.', '', 1).isdigit():
                eval_stack.append(float(token))
            elif token in ['+', '-', '*', '/']:
                val2 = eval_stack.pop()
                val1 = eval_stack.pop()
                
                if token == '+': result = val1 + val2
                elif token == '-': result = val1 - val2
                elif token == '*': result = val1 * val2
                elif token == '/': result = val1 / val2 if val2 != 0 else 0.0
                    
                eval_stack.append(result)
                
        return eval_stack[0] if eval_stack else 0.0

# ------------------------------------------------------------------------------
# PHASE 2 - POINT 1: BINARY TREE & BST INDEX STRUCTURES
# ------------------------------------------------------------------------------

class BSTNode:
    """A single node element inside the Binary Tree hierarchy."""
    def __init__(self, name, runs):
        self.name = name
        self.runs = runs
        self.left = None   # Pointer for left child node
        self.right = None  # Pointer for right child node


class CSKPerformanceBST:
    """A non-linear tree handling both generic and sorted structural profiles."""
    def __init__(self):
        self.root = None

    # --------------------------------------------------------------------------
    # PHASE 2 - POINT 1: PLAIN BINARY TREE (GENERIC HIERARCHICAL REPRESENTATION)
    # --------------------------------------------------------------------------
    def insert_plain_binary(self, name, runs):
        """Generic structural insertion without numerical sorting constraints."""
        new_node = BSTNode(name, runs)
        if not self.root:
            self.root = new_node
            return
        
        queue = [self.root]
        while queue:
            current = queue.pop(0)
            if not current.left:
                current.left = new_node
                break
            else:
                queue.append(current.left)
                
            if not current.right:
                current.right = new_node
                break
            else:
                queue.append(current.right)

    # --------------------------------------------------------------------------
    # PHASE 2 - POINT 3: BINARY SEARCH TREE (EFFICIENT SORTED STORAGE)
    # --------------------------------------------------------------------------
    def insert_player(self, name, runs):
        """Public method to insert a player record using BST sorting laws."""
        new_node = BSTNode(name, runs)
        if not self.root:
            self.root = new_node
        else:
            self._insert_recursive(self.root, new_node)

    def _insert_recursive(self, current_node, new_node):
        """Recursive worker sorting nodes left (lesser) and right (greater)."""
        if new_node.runs < current_node.runs:
            if not current_node.left:
                current_node.left = new_node
            else:
                self._insert_recursive(current_node.left, new_node)
        else:
            if not current_node.right:
                current_node.right = new_node
            else:
                self._insert_recursive(current_node.right, new_node)

# ------------------------------------------------------------------------------
# PHASE 2 - POINT 2: TREE TRAVERSALS (ASCENDING ROSTER IN-ORDER TRAVERSAL)
# ------------------------------------------------------------------------------
    def get_ascending_roster(self, node, sorted_list):
        """
        Executes a recursive In-Order Traversal strategy (Left -> Root -> Right)
        to compile the player squad sorted from lowest run-scorer to highest.
        """
        # Base Case: Stop if the recursive scanner hits a blank leaf boundary
        if node is None:
            return
            
        # 1. Traverse the entire left child branch recursively
        self.get_ascending_roster(node.left, sorted_list)
        
        # 2. Process and log the parent node's data in the list array
        sorted_list.append(f"{node.name} ({node.runs} runs)")
        
        # 3. Traverse the entire right child branch recursively
        self.get_ascending_roster(node.right, sorted_list)

# ==============================================================================
# PHASE 3 - POINT 3: PRIORITY-BASED PROCESSING (FITNESS HEAP SYSTEM)
# ==============================================================================

class HeapInjuryRecord:
    """A data structure container storing an injury profile with a priority score."""
    def __init__(self, player_name, injury_type, urgency_priority):
        self.player_name = player_name
        self.injury_type = injury_type
        self.priority = urgency_priority  # Rank weight: High numbers indicate high urgency


class CSKFitnessPriorityHeap:
    """Manages injured players using a simulated Max-Heap priority structure."""
    def __init__(self):
        self.heap_ward = []

    def push_to_heap(self, player_name, injury_type, urgency_priority):
        """Inserts a player profile and sorts them by medical priority weight."""
        record = HeapInjuryRecord(player_name, injury_type, urgency_priority)
        self.heap_ward.append(record)
        # Simulate Heap sort: keep the list sorted from highest priority to lowest
        self.heap_ward.sort(key=lambda x: x.priority, reverse=True)
        print(f"🏥 Heap Logged: {player_name} ('{injury_type}') added with Urgency Priority: {urgency_priority}/10.")

    def pop_highest_priority(self):
        """Pops and returns the highest priority player from the top of the heap for immediate treatment."""
        if not self.heap_ward:
            print("\n🏥 Heap Ward Status: All player files are clear. Clinic heap structure empty!")
            return None
            
        # Max-Heap rule: item at index 0 is always the absolute highest priority case
        treated_case = self.heap_ward.pop(0)
        print(f"\n🩺 Heap Assessment: Doctor checking out highest priority emergency case...")
        
        # 🟢 UPDATED STATEMENT: Focuses strictly on treatment execution without returning them to the base squad
        print(f"🏥 Medical Update: {treated_case.player_name} has been processed for their '{treated_case.injury_type}' (Priority {treated_case.priority}) and moved to active clinical rehabilitation ward.")
        return treated_case


    def display_heap_ward(self):
        """Lists all players currently waiting sorted by priority score."""
        if not self.heap_ward:
            print("   -> Priority heap ward is currently empty. No active injuries.")
            return
            
        print("   Current Medical Ward Heap (Highest priority processed first):")
        for index, case in enumerate(self.heap_ward, 1):
            print(f"      [{index}] Player: {case.player_name:<18} | Priority: {case.priority}/10 | Injury: {case.injury_type}")

# ------------------------------------------------------------------------------
# PHASE 2 - POINT 4 & 5: GRAPH INTERACTIVE REPRESENTATION & BFS TRAVERSAL
# ------------------------------------------------------------------------------
class CSKTourGraph:
    """Manages the tournament itinerary using a Graph Adjacency List layout."""
    def __init__(self):
        # Point 4: Introducing Graph Representation via a Python mapping dictionary
        # Sample direct-flight connections between five tournament cities.
        self.adjacency_list = {
            "Chennai": ["Mumbai", "Bengaluru", "Hyderabad"],
            "Mumbai": ["Chennai", "Bengaluru", "Delhi", "Hyderabad"],
            "Bengaluru": ["Chennai", "Mumbai"],
            "Delhi": ["Mumbai"],
            "Hyderabad": ["Chennai", "Mumbai"]
        }


    def display_adjacency_list(self):
        """Prints the raw map connection layout directly to screen."""
        print("   🌐 --- TOURNAMENT GRAPH ADJACENCY LIST ---")
        for city, connections in self.adjacency_list.items():
            print(f"      📍 City Venue: {city:<12} -> Direct Connections: {', '.join(connections)}")

    def execute_bfs_route(self, origin_city, destination_city):
        """
        Return a route with the fewest connections between two registered cities.
        """
        city_lookup = {city.casefold(): city for city in self.adjacency_list}
        origin = city_lookup.get(origin_city.strip().casefold())
        destination = city_lookup.get(destination_city.strip().casefold())

        if origin is None:
            raise ValueError(f"{origin_city!r} is not registered in the schedule.")
        if destination is None:
            raise ValueError(f"{destination_city!r} is not registered in the schedule.")
        if origin == destination:
            return [origin]

        if destination in self.adjacency_list[origin]:
            return [origin, destination]

        parents = {origin: None}
        tracking_queue = deque([origin])

        while tracking_queue:
            current_city = tracking_queue.popleft()
            for neighbor in self.adjacency_list[current_city]:
                if neighbor not in parents:
                    parents[neighbor] = current_city
                    if neighbor == destination:
                        route = [destination]
                        while route[-1] != origin:
                            route.append(parents[route[-1]])
                        return list(reversed(route))
                    tracking_queue.append(neighbor)

        return None


# ==============================================================================
# PHASE 3 - POINT 1: ROSTER SEARCHING ENGINES (LINEAR & BINARY LOOKUPS)
# ==============================================================================

class CSKAnalyticsSearchEngine:
    """Utility class hosting specialized search algorithms for player registries."""
    
    @staticmethod
    def execute_linear_search_by_name(raw_data_matrix, target_name):
        """
        Scans the raw data table row-by-row sequentially to find a text match.
        Time Complexity: O(N) Linear Time - Ideal for un-ordered text strings.
        """
        search_term = target_name.strip().lower()
        
        # Loop sequentially step-by-step from index 0 down to the end
        for index, row in enumerate(raw_data_matrix):
            # row[1] contains the string name field (e.g., 'MS Dhoni')
            player_id, name, role, runs, wickets = row    
            if row[1].strip().lower() == search_term:
                return index, row  # Returns the index slot and the matching record array
                
        return -1, None  # Returns -1 if the coach types a name not on the sheet

    @staticmethod
    def execute_binary_search_by_id(raw_data_matrix, target_id):
        """
        Executes a high-speed Divide-and-Conquer look up on pre-sorted integer arrays.
        Time Complexity: O(log N) Logarithmic Time - Ideal for numeric database lookups.
        """
        # Constraint: Binary Search strictly requires a sorted data matrix.
        # We create a local clone copy and sort it numerically by Player ID (index 0).
        sorted_matrix = sorted(raw_data_matrix, key=lambda x: int(x[0]))
        
        low = 0
        high = len(sorted_matrix) - 1
        
        while low <= high:
            mid = (low + high) // 2
            current_id = int(sorted_matrix[mid][0])  # Convert string ID to structural integer
            
            if current_id == target_id:
                return mid, sorted_matrix[mid]  # Target found at the midpoint position
            elif current_id < target_id:
                low = mid + 1   # Throw away the entire left half of the data pool
            else:
                high = mid - 1  # Throw away the entire right half of the data pool
                
        return -1, None  # Target numeric ID does not exist in registry database


# ==============================================================================
# PHASE 3 - POINT 3: COMBINED (SORTING AND SEARCHING)
# ==============================================================================

    @staticmethod
    def execute_combined_workflow_filter(raw_data_matrix, min_wickets_threshold):
        """
        PHASE 3 - POINT 3: COMBINED SORT-THEN-SEARCH WORKFLOW PIPELINE
        1. Employs Quick Sort to dynamically arrange the roster by wickets (descending).
        2. Executes a Binary Search boundary scan to pinpoint the cutoff index.
        """
        # Step 1: Sort the data using our custom Quick Sort implementation
        # (Leverages the CSKLeaderboardSorter we built earlier)
        sorted_leaderboard = CSKLeaderboardSorter.generate_bowling_leaderboard(raw_data_matrix)
        
        # Step 2: Run a Binary Search to locate the cutoff boundary index
        low = 0
        high = len(sorted_leaderboard) - 1
        cutoff_index = -1
        
        while low <= high:
            mid = (low + high) // 2
            # Unpack the wickets count (index 4) at the midpoint position
            current_wickets = int(sorted_leaderboard[mid][4])
            
            # Since the array is sorted descending, higher wickets are on the left.
            # If current node satisfies the threshold, it could be our boundary limit.
            if current_wickets >= min_wickets_threshold:
                cutoff_index = mid  # Tentatively store this index position
                low = mid + 1       # Push rightward to find the absolute last matching bowler
            else:
                high = mid - 1      # Look leftward where wickets numbers are higher
                
        # Slice and return only the subset segment matching the threshold parameters
        if cutoff_index != -1:
            return sorted_leaderboard[:cutoff_index + 1]
        return []

# ==============================================================================
# PHASE 3 - POINT 2: SORTING (QUICK SORT)
# ==============================================================================

class CSKLeaderboardSorter:
    @classmethod
    def generate_bowling_leaderboard(cls, raw_data_matrix):
        matrix_copy = list(raw_data_matrix)
        cls._execute_quick_sort_recursive(matrix_copy, 0, len(matrix_copy) - 1)
        return matrix_copy

    @classmethod
    def _execute_quick_sort_recursive(cls, arr, low, high):
        if low < high:
            pivot_index = cls._partition_descending(arr, low, high)
            cls._execute_quick_sort_recursive(arr, low, pivot_index - 1)
            cls._execute_quick_sort_recursive(arr, pivot_index + 1, high)

    @classmethod
    def _partition_descending(cls, arr, low, high):
        pivot_wickets = int(arr[high][4])
        i = low - 1
        for j in range(low, high):
            current_wickets = int(arr[j][4])
            if current_wickets >= pivot_wickets:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1



# ==============================================================================
# INTERACTIVE INTERFACE DASHBOARD (MAIN MENU ROUTINE)
# ==============================================================================
def launch_cricket_dashboard():
    opener1_name = csk_raw_data[1][1]  # Ruturaj Gaikwad
    opener2_name = csk_raw_data[5][1]  # Sanju Samson
    
    back_man1 = csk_raw_data[3][1]     # Shivam Dube
    back_man2 = csk_raw_data[6][1]     # Dewald Brevis
    back_man3 = csk_raw_data[0][1]     # MS Dhoni
    
    bowler_name = csk_raw_data[4][1]   # Matheesha Pathirana

    print("\n" + "="*70)
    print(" 🏏 MATCH INITIATED: Chennai Super Kings Opening Lineup Registered!")
    print(f"    -> Opening Batsman 1: {opener1_name}")
    print(f"    -> Opening Batsman 2: {opener2_name}")
    print("="*70)
    
    dugout = CSKBattingDugoutQueue()
    print("\n[Pre-loading Middle Order to Batting Dugout Queue (FIFO)]:")
    dugout.enqueue_player(back_man1)
    dugout.enqueue_player(back_man2)
    dugout.enqueue_player(back_man3)
    
    active_over = LiveOverStack(bowler_name)
    rehab_heap = CSKFitnessPriorityHeap()
    tour_schedule = CSKTourGraph()

    while True:
        print("\n" + "="*70)
        print("    CRICKET ANALYTICS AND MANAGEMENT SYSTEM FOR CHENNAI SUPER KINGS")
        print("="*70)
        print(" 1. View Roster Database (Point 1 Dataset Input Table)")
        print(" 2. Track Player Form (Point 2 Linked List + Recursive Mode Analyzer)")
        print(" 3. Run Live Ball Scoreboard / Undo (Point 3 Live Over Stack)")
        print(" 4. Manage Batting Dugout Sequence (Point 3 Next-Man-In Queue)")
        print(" 5. Calculate Player Batting Average (Formula Expression Stack)")
        print(" 6. Calculate Player Strike Rate (Formula Expression Stack)")
        print(" 7. View Sorted Squad by Runs (BST In-Order Traversal)")
        print(" 8. Manage Rehabilitation Clinic (Fitness Priority Stack)")
        print(" 9. View Tour Match Schedule Map (Graph Adjacency List + BFS)")
        print(" 10. Execute Core Search Engines (Linear vs. Binary Search Match-ups)")
        print(" 11. Generate Bowling Leaderboard (Custom Descending Quick Sort)")    
        print(" 12. Wicket Integrated Analytics Filter (Workflow: Quick Sort + Binary Search)")        
        print(" 13. Priority-First Greedy Drill Scheduler")
        print(" 14. Exit System Dashboard")
        print("="*70)
        
        choice = input("👉 Enter choice (1-14): ").strip()
        if choice == "1":
            print("\n📋 --- ACTIVE ROSTER DATA REGISTRY TABLE ---")
            for row in csk_raw_data:
                print(f" 📋 ID: {row[0]:<4} | Player: {row[1]:<18} | Role: {row[2]:<12} | Runs: {row[3]:<5} | Wickets: {row[4]}")
                
        elif choice == "2":
            print("\n--- LINKED LIST HISTORY TRACKER PROFILE ---")
            search_name = input("👉 Enter player name from the roster (e.g., MS Dhoni): ").strip()
            if search_name.lower() not in roster_lookup:
                print("❌ Player not found in active roster list.")
                continue
            matched_profile = roster_lookup[search_name.lower()]
            actual_name = matched_profile[1]
            try:
                score_in = int(input(f"👉 Enter recent runs scored by {actual_name}: "))
                if actual_name.lower() not in player_histories:
                    player_histories[actual_name.lower()] = PlayerFormTracker()
                player_histories[actual_name.lower()].append_new_score(score_in)
                print(f"✅ Form History Chain: {player_histories[actual_name.lower()].fetch_history_string()}")
                print(f"📊 Recursive Analysis: Most Frequent Score -> {player_histories[actual_name.lower()].get_most_frequent_score()}")
            except ValueError:
                print("❌ Invalid input entry. Whole numbers only.")
                
        elif choice == "3":
            print(f"\n--- LIVE OVER SCORER STACK (Active Bowler: {active_over.bowler}) ---")
            print(f"ℹ️ Current Over Progress: {active_over.legal_balls}/6 legal balls")
            print(" Commands: Type runs (0,1,2,4,6) | 'W' (Wicket) | 'WD' (Wide) | 'NB' (No-Ball) | 'U' (Undo)")
            outcome = input("👉 Enter delivery outcome: ").strip().upper()
            if outcome == 'U': active_over.pop_delivery()
            elif outcome in ['0', '1', '2', '4', '6', 'W', 'WD', 'NB']: active_over.push_delivery(outcome)
            else: print("❌ Invalid scoreboard option token entered.")
                
        elif choice == "4":
            print("\n--- LIVE DUGOUT ROTATION QUEUE LINEUP ---")
            print(" 1. Pad Up a New Batter to Bench (Enqueue)")
            print(" 2. Call Up Next Batsman - Wicket Event (Dequeue)")
            sub_choice = input("👉 Enter action (1-2): ").strip()
            if sub_choice == "1":
                name_in = input("👉 Enter player name to join dugout line: ").strip()
                dugout.enqueue_player(name_in)
            elif sub_choice == "2": dugout.dequeue_player()
            else: print("❌ Invalid dugout selection.")
                
        elif choice == "5":
            print("\n--- BATTING AVERAGE FORMULA PARSER & CALCULATOR ---")
            formula = "runs / matches"
            postfix = AdvancedFormulaParser.convert_infix_to_postfix(formula)
            print(f"   1. Human Infix Formula : {formula}")
            print(f"   2. Machine Postfix Form: {postfix}")
            print("------------------------------------------------------------")
            try:
                r_val = float(input("👉 Enter total career runs: "))
                m_val = float(input("👉 Enter total matches played: "))
                v_map = {"runs": r_val, "matches": m_val}
                ans = AdvancedFormulaParser.evaluate_postfix(postfix, v_map)
                print(f"\n✅ Resulting Batting Average: {ans:.2f} runs per match")
            except ValueError: print("❌ Numerical fields only.")
                
        elif choice == "6":
            print("\n--- STRIKE RATE FORMULA PARSER & CALCULATOR ---")
            formula = "runs / balls * 100"
            postfix = AdvancedFormulaParser.convert_infix_to_postfix(formula)
            print(f"   1. Human Infix Formula : {formula}")
            print(f"   2. Machine Postfix Form: {postfix}")
            print("------------------------------------------------------------")
            try:
                r_val = float(input("👉 Enter runs scored in the match: "))
                b_val = float(input("👉 Enter total balls faced: "))
                v_map = {"runs": r_val, "balls": b_val}
                ans = AdvancedFormulaParser.evaluate_postfix(postfix, v_map)
                print(f"\n✅ Resulting Strike Rate: {ans:.2f}%")
            except ValueError: print("❌ Numerical fields only.")

        elif choice == "7":
            print("\n--- PERFORMANCE TREE INDEX REPORT (BST INITIALIZATION) ---")
            print("Populating Binary Search Tree hierarchy from raw dataset input matrix...")
            performance_tree = CSKPerformanceBST()
            for row in csk_raw_data:
                player_name = row[1]
                career_runs = int(row[3])
                performance_tree.insert_player(player_name, career_runs)
            ascending_squad = []
            performance_tree.get_ascending_roster(performance_tree.root, ascending_squad)
            print("\n📈 Roster View (Ascending Order Traversal Path Route):")
            for index, profile in enumerate(ascending_squad, 1):
                print(f"   Node {index}: {profile}")

        elif choice == "8":
            print("\n--- ROSTER FITNESS TRACKING / PRIORITY HEAP WARD ---")
            print(" 1. Log New Injury Case Entry (Push to Priority Heap)")
            print(" 2. Clear Highest Urgency Emergency Case (Pop from Max-Heap)")
            print(" 3. View Current Active Priority Heap Patients")
            sub_choice = input("👉 Enter clinic action (1-3): ").strip()
            
            if sub_choice == "1":
                name_in = input("👉 Enter injured player name: ").strip()
                injury_in = input(f"👉 What type of injury has occurred to {name_in}? ").strip()
                try:
                    priority_in = int(input("👉 Enter Urgency Priority Score (1-10, where 10 is critical): "))
                    rehab_heap.push_to_heap(name_in, injury_in, priority_in)
                except ValueError:
                    print("❌ Priority must be a whole number between 1 and 10.")
            elif sub_choice == "2":
                rehab_heap.pop_highest_priority()
            elif sub_choice == "3":
                print("\n📋 --- CLINIC PRIORITY WARD PATIENTS LIST (HEAP ORDER) ---")
                rehab_heap.display_heap_ward()
            else:
                print("❌ Invalid operation selection index choice.")

        elif choice == "9":
            print("\n--- TOURNAMENT MATCH SCHEDULE GRAPH ROUTING ---")
            print(" 1. View Schedule Network Structure (Point 4 Adjacency List)")
            print(" 2. Check Route Between Two Cities (Direct Connection + BFS)")
            sub_choice = input("👉 Enter schedule operation (1-2): ").strip()
            
            if sub_choice == "1":
                tour_schedule.display_adjacency_list()
            elif sub_choice == "2":
                origin_city = input("👉 Enter current city (e.g., Chennai): ").strip()
                destination_city = input("👉 Enter next match city (e.g., Hyderabad): ").strip()
                try:
                    route = tour_schedule.execute_bfs_route(origin_city, destination_city)
                except ValueError as error:
                    print(f"❌ {error}")
                else:
                    if route is None:
                        print(f"❌ No route is available in the sample network from {origin_city} to {destination_city}.")
                    elif len(route) == 1:
                        print(f"📍 The team is already in {route[0]}; no travel is needed.")
                    elif len(route) == 2:
                        print(f"✅ Direct connection found in the sample network: YES")
                        print(f"   🗺️ Route: {' -> '.join(route)} (0 stops)")
                    else:
                        print("ℹ️ Direct connection found in the sample network: NO")
                        print(f"✅ Shortest route by number of connections: {' -> '.join(route)}")
                        print(f"   Stops: {len(route) - 2}")
            else:
                print("❌ Invalid map menu selection indicator.")

        elif choice == "10":
            print("\n--- ROSTER DATABASE CORE SEARCH ENGINES ---")
            print(" 1. Coach's Live Match-Day Name Scan (Linear Search - O(N))")
            print(" 2. Management Backend Auction ID Query (Binary Search - O(log N))")
            sub_choice = input("👉 Enter search operation context (1-2): ").strip()
            
            if sub_choice == "1":
                query_name = input("👉 Enter player name to search (e.g., Ravindra Jadeja): ").strip()
                idx, record = CSKAnalyticsSearchEngine.execute_linear_search_by_name(csk_raw_data, query_name)
                if idx != -1:
                    print(f"\n🔍 [Linear Search Match Found at Row {idx}]:")
                    print(f"   📋 ID: {record[0]:<4} | Player: {record[1]:<18} | Role: {record[2]:<12} | Runs: {record[3]:<5} | Wickets: {record[4]}")
                else:
                    print("❌ Search Complete: Player name not registered in live squad.")
                    
            elif sub_choice == "2":
                try:
                    query_id = int(input("👉 Enter unique numeric Player ID to search (e.g., 8): "))
                    idx, record = CSKAnalyticsSearchEngine.execute_binary_search_by_id(csk_raw_data, query_id)
                    if idx != -1:
                        print(f"\n⚡ [Binary Search Match Found via Sorted Midpoint index {idx}]:")
                        print(f"   📋 ID: {record[0]:<4} | Player: {record[1]:<18} | Role: {record[2]:<12} | Runs: {record[3]:<5} | Wickets: {record[4]}")
                        print("   ℹ️ Efficiency Note: Lookups executed via Logarithmic divide-and-conquer steps.")
                    else:
                        print("❌ Search Complete: Numerical Player ID not registered in registry database.")
                except ValueError:
                    print("❌ Input Validation Error: Player ID fields must be whole integers.")
            else:
                print("❌ Invalid search selection action layout.")

        elif choice == "11":
            print("\n👑 --- CSK OFFICIAL BOWLING LEADERBOARD (MOST WICKETS TO FEWEST) ---")
            print("Executing custom Quick Sort partition on wickets vector column...")
            ranked_leaderboard = CSKLeaderboardSorter.generate_bowling_leaderboard(csk_raw_data)
            
            print("\n🏆 RANK | PLAYER NAME         | ROLE            | WICKETS TAKEN")
            print("-" * 65)
            for rank, record in enumerate(ranked_leaderboard, 1):
                medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"[{rank}]"
                print(f" {medal:<5} | {record[1]:<19} | {record[2]:<15} | {record[4]:<5} wickets")
            print("-" * 65)
            print(" ℹ️ Algorithm Note: Array partitioned recursively in average O(N log N) runtime.")

        elif choice == "12":
            print("\n🔍 --- CSK INTEGRATED WORKFLOW PIPELINE ANALYTICS ---")
            print("Goal: Filter and display top bowlers matching a minimum performance benchmark.")
            try:
                threshold = int(input("👉 Enter minimum wickets performance threshold (e.g., 4): "))
                
                print(f"\n⚡ Running Data Workflow Pipeline...")
                print("   [Step 1]: Running Quick Sort partition on wickets metrics...")
                print("   [Step 2]: Executing Binary Search boundary lookup down sorted layers...")
                
                filtered_squad = CSKAnalyticsSearchEngine.execute_combined_workflow_filter(csk_raw_data, threshold)
                
                if filtered_squad:
                    print(f"\n📊 [Analysis Complete]: Found {len(filtered_squad)} bowlers matching criteria (Wickets >= {threshold}):")
                    print("🏆 RANK | PLAYER NAME         | ROLE            | TOTAL WICKETS")
                    print("-" * 65)
                    for rank, record in enumerate(filtered_squad, 1):
                        medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"[{rank}]"
                        print(f" {medal:<5} | {record[1]:<19} | {record[2]:<15} | {record[4]:<5} wickets")
                    print("-" * 65)
                else:
                    print(f"\n❌ Analysis Complete: No bowlers in the squad currently match a benchmark of {threshold}+ wickets.")
            except ValueError:
                print("❌ Input Validation Error: Wickets boundaries must be whole integers.")

        elif choice == "13":
            print("\n--- PHASE 4: PRIORITY-FIRST GREEDY DRILL SCHEDULING ---")
            print("1. Practice Day 1")
            print("2. Practice Day 2")
            while True:
                day_choice = input("👉 Choose a practice dataset (1-2): ").strip()
                if day_choice in phase4_practice_days:
                    break
                print("❌ Choose 1 or 2.")

            day_name, practice_sessions = phase4_practice_days[day_choice]
            print(f"\n{day_name}")
            print("Assign each drill a priority from 1 (lowest) to 5 (highest).")
            print(f"Drills to prioritize (n = {len(practice_sessions)}):")
            print("ID   | PRACTICE DRILL             | START | FINISH")
            print("-" * 60)
            priorities = {}
            for session_id, name, start_time, finish_time in practice_sessions:
                print(
                    f"{session_id:<4} | {name:<26} | "
                    f"{format_session_time(start_time)}  | "
                    f"{format_session_time(finish_time)}"
                )

            for session_id, _, _, _ in practice_sessions:
                while True:
                    try:
                        priority = int(input(
                            f"👉 Priority for {session_id} (1-5): "
                        ).strip())
                    except ValueError:
                        print("❌ Enter a whole-number priority from 1 to 5.")
                        continue
                    if 1 <= priority <= 5:
                        priorities[session_id] = priority
                        break
                    print("❌ Priority must be from 1 to 5.")

            decisions, selected_drills = select_priority_practice_drills(
                practice_sessions,
                priorities
            )
            print("\nGreedy rule: consider highest priority first.")
            print("Tie-break: earliest finish, then original dataset order.")
            print("Accept a drill only if it does not overlap any already selected drill.")
            print("\nDRILL RESULTS (CHRONOLOGICAL BY START TIME)")
            chronological_decisions = sorted(
                decisions,
                key=lambda decision: (decision[0][2], decision[0][3])
            )
            for drill, selected, conflicts in chronological_decisions:
                session_id, name, start_time, finish_time = drill
                status = "SELECTED" if selected else "SKIPPED"
                reason = (
                    "no overlap"
                    if selected
                    else "overlaps " + ", ".join(item[0] for item in conflicts)
                )
                print(
                    f" {status} | priority {priorities[session_id]} | "
                    f"{session_id}: {name} "
                    f"({format_session_time(start_time)}-{format_session_time(finish_time)}) "
                    f"| {reason}"
                )

            print("\nSELECTED DRILLS (CHRONOLOGICAL)")
            for session_id, name, start_time, finish_time in selected_drills:
                print(
                    f" {session_id}: {name} "
                    f"(priority {priorities[session_id]}, "
                    f"{format_session_time(start_time)}-{format_session_time(finish_time)})"
                )
            print(
                f"✅ Selected {len(selected_drills)} non-overlapping drills "
                f"from {len(practice_sessions)}."
            )
            print(
                "This priority-first greedy heuristic does not guarantee the "
                "maximum total priority."
            )
            print("Time complexity: O(n log n) for sorting plus O(n^2) overlap checks.")

        elif choice == "14":
            print("\nShutting down system dashboard. Goodbye Coach!")
            break
        else:
            print("\n❌ Invalid choice layout. Please enter a valid number from the dashboard menu.")

if __name__ == "__main__":
    launch_cricket_dashboard()
