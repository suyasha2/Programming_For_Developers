class HydropowerNode:
    """Represents a potential hydropower plant"""
    
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class CascadeOptimizer:
    def __init__(self):
        # Initialize with a very small number to handle all-negative scenarios
        self.max_net_power = float('-inf')

    def find_max_generation(self, root: HydropowerNode) -> int:
        def solve(node):
            if not node:
                return 0

            # 1. Calculate max power from left and right tributaries
            # Ignore branches that reduce net power
            left_tributary = max(solve(node.left), 0)
            right_tributary = max(solve(node.right), 0)

            # 2. Potential path sum if this node connects both tributaries
            current_sequence_sum = node.val + left_tributary + right_tributary

            # 3. Update global maximum
            self.max_net_power = max(self.max_net_power, current_sequence_sum)

            # 4. Return best single path to parent
            return node.val + max(left_tributary, right_tributary)

        solve(root)
        return self.max_net_power


# ---- Execution Example ----
if __name__ == "__main__":
    # Example Tree: [-10, 9, 20, null, null, 15, 7]
    root = HydropowerNode(-10)
    root.left = HydropowerNode(9)
    root.right = HydropowerNode(20)
    root.right.left = HydropowerNode(15)
    root.right.right = HydropowerNode(7)

    optimizer = CascadeOptimizer()
    print("Maximum Generation:", optimizer.find_max_generation(root))