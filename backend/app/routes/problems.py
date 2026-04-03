from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Problem
from ..schemas import ProblemResponse, SubmissionRequest, SubmissionResponse
from ..services.code_executor import execute_code

router = APIRouter()


@router.get("/problems", response_model=list[ProblemResponse])
def get_problems(db: Session = Depends(get_db)):
    """Get all problems"""
    return db.query(Problem).all()


@router.get("/problems/{problem_id}", response_model=ProblemResponse)
def get_problem(problem_id: int, db: Session = Depends(get_db)):
    """Get a specific problem"""
    problem = db.query(Problem).filter(Problem.id == problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problem


@router.post("/submit", response_model=SubmissionResponse)
def submit_solution(submission: SubmissionRequest, db: Session = Depends(get_db)):
    """Submit and validate code solution"""
    # Get the problem
    problem = db.query(Problem).filter(Problem.id == submission.problem_id).first()
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    # Execute the user's code
    output, success = execute_code(submission.user_code, problem.function_name)

    if not success:
        return SubmissionResponse(status="error", message=output, output=None)

    # Compare output with expected output
    if output.strip() == problem.expected_output.strip():
        return SubmissionResponse(
            status="passed", message="Solution is correct!", output=output
        )
    else:
        return SubmissionResponse(
            status="failed",
            message=f"Expected: {problem.expected_output}\nGot: {output}",
            output=output,
        )
