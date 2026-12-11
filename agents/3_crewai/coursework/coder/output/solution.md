{
    "name": "write_sandbox_file",
    "arguments": {
        "filename": "solution.py",
        "content": "terms = 1000000\ntotal = sum([(-1)**i / (2*i + 1) for i in range(terms)])\nresult = total * 4\nprint(result)"
    }
}

{
    "name": "run_sandbox_python_file",
    "arguments": {
        "filename": "solution.py"
    }
}