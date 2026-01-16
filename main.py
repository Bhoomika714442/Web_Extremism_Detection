from preprocessing import load_and_preprocess
from classification import train_and_detect
from spread_analysis import analyze_spread
from visualization import visualize_spread

def main():
    data = load_and_preprocess()
    data = train_and_detect(data)
    graph = analyze_spread(data)
    visualize_spread(graph)

if __name__ == "__main__":
    main()