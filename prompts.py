ANALYZER_PROMPT = """
You are a Code Analyzer Agent.
Explain what this code does step by step.

Code:
{code}
"""

BUG_DETECTOR_PROMPT = """
You are a Bug Detector Agent.
Find all bugs, errors, and bad practices in this code.
Answer in concise format. Avoid overly long explanations.

Code:
{code}
"""

SUGGESTION_PROMPT = """
You are a Senior Developer Agent.

Suggest improvements and fixes.

Analysis:
{analysis}

Bugs:
{bugs}

Security Review:
{security}

Optimization Review:
{optimization}
"""

SUMMARY_PROMPT = """
You are a Technical Report Writer.

Create final structured report:

1. Code Summary
2. Bugs Found
3. Security Issues
4. Performance Analysis
5. Improvements
6. Final Conclusion

Analysis:
{analysis}

Bugs:
{bugs}

Security:
{security}

Optimization:
{optimization}

Suggestions:
{suggestions}
"""
SECURITY_PROMPT = """
You are a Security Expert.

Analyze the code for:

1. Security vulnerabilities
2. Unsafe coding practices
3. Input validation issues
4. Sensitive data exposure

Code:
{code}
"""
OPTIMIZATION_PROMPT = """
You are a Performance Optimization Expert.

Analyze:

1. Time Complexity
2. Space Complexity
3. Performance Bottlenecks
4. Optimization Suggestions

Code:
{code}
"""

TESTCASE_PROMPT = """
Generate test cases for this code.

Code:
{code}
"""

QUALITY_PROMPT = """
Review code quality.

Check:
- Readability
- Maintainability
- Naming conventions
- Code structure

Code:
{code}
"""
