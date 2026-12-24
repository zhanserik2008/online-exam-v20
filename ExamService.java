public class ExamService {
    public void startExam() {
        System.out.println("Емтихан басталды.");
    }

    public void publishResult(ExamResult result) {
        System.out.println("Нәтиже жарияланды: " + result.score + " балл");
    }

    public boolean isPassed(double score) {
        return score >= 50;
    }
}
