import os


class MindMapLeaf:
    def __init__(self, name, shape):
        self.name = name
        self.shape = shape

    def get_shape_representation(self):
        shapes = {
            "circle" : "(({}))",
            "oval" : "({})",
            "square" : "[{}]",
            "cloud" : "){}(",
            "hexagon" : "{{{{{}}}}}",
            "bang" : ")){}((",
        }
        return shapes.get(self.shape,"{}")

    def get_str(self, indent=0) -> str:
        return ' ' * indent + str(self) + os.linesep

    def display(self, indent=0):
        print(' ' * indent + str(self))

    def __str__(self):
        return self.get_shape_representation().format(self.name)

def main():
    mml = MindMapLeaf("MindMapLeaf", "cloud")
    mml.display()
    print(mml.get_str())

if __name__ == "__main__":
    main()