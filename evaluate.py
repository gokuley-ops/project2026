import time
from chatbot import parse_intent

def evaluate_performance():
    """
    Evaluates the performance of the Natural Language Interface.
    This simulates a performance testing suite for the EdTech Chatbot.
    """
    print("Starting Performance Evaluation for EdTech NLI...")
    print("-" * 50)
    
    # Test dataset mapping natural language queries to their expected intents
    test_cases = [
        # Help queries
        ("What can you do for me?", "help"),
        ("I need some help", "help"),
        ("Show me the commands", "help"),
        
        # Status queries
        ("Show system status", "status"),
        ("Is the learning platform up?", "status"),
        ("Check if the database is running", "status"),
        
        # Deployment queries
        ("Deploy new course module", "deploy"),
        ("Update the backend application", "deploy"),
        ("Push the latest release", "deploy"),
        
        # Metrics queries
        ("Show student metrics", "metrics"),
        ("Get database error logs", "metrics"),
        ("What is the current cpu usage?", "metrics"),
        
        # Server operations queries
        ("Restart the testing server", "server"),
        ("Stop the database", "server"),
        ("Start up the video stream server", "server"),
        
        # Unknown queries (Should fallback gracefully)
        ("Make me a coffee", "unknown"),
        ("What is the weather today?", "unknown")
    ]
    
    total_tests = len(test_cases)
    passed_tests = 0
    
    print(f"Loaded {total_tests} test cases.\n")
    
    for i, (query, expected_intent) in enumerate(test_cases, 1):
        # Simulate processing time
        time.sleep(0.1)
        
        # Get intent from chatbot's parser
        predicted_intent = parse_intent(query)
        
        # Evaluate
        if predicted_intent == expected_intent:
            passed_tests += 1
            status = "✅ PASS"
        else:
            status = f"❌ FAIL (Expected: {expected_intent}, Got: {predicted_intent})"
            
        print(f"Test {i}/{total_tests}: '{query}'")
        print(f"Result: {status}\n")
        
    print("-" * 50)
    
    # Calculate performance metrics
    accuracy = (passed_tests / total_tests) * 100
    
    print("Performance Metrics:")
    print(f"Total Queries Evaluated: {total_tests}")
    print(f"Successful Matches:      {passed_tests}")
    print(f"Failed Matches:          {total_tests - passed_tests}")
    print(f"Overall Accuracy:        {accuracy:.2f}%")
    
    if accuracy >= 80:
        print("\nEvaluation Conclusion: Excellent. The NLI accurately maps most EdTech operational commands.")
    elif accuracy >= 50:
        print("\nEvaluation Conclusion: Acceptable. The NLI works but needs more keyword variations.")
    else:
        print("\nEvaluation Conclusion: Poor. The NLI logic requires significant improvement.")

if __name__ == "__main__":
    evaluate_performance()
