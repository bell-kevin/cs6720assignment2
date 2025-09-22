package astfix;

import com.github.javaparser.StaticJavaParser;
import com.github.javaparser.ast.CompilationUnit;
import com.github.javaparser.ast.body.ClassOrInterfaceDeclaration;
import com.github.javaparser.ast.body.MethodDeclaration;
import com.github.javaparser.ast.expr.*;
import com.github.javaparser.ast.stmt.*;
import com.github.javaparser.ast.NodeList;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public class ASTFixer {
    public static void main(String[] args) throws IOException {
        if (args.length < 1) {
            System.err.println("Usage: ASTFixer <path-to-CSGradMath.java>");
            System.exit(1);
        }

        Path inputPath = Paths.get(String.join(" ", args)).toAbsolutePath();
        String code = Files.readString(inputPath);

        CompilationUnit cu = StaticJavaParser.parse(code);

        ClassOrInterfaceDeclaration clazz = cu.findFirst(ClassOrInterfaceDeclaration.class,
                        c -> c.getNameAsString().equals("CSGradMath"))
                .orElseThrow(() -> new IllegalStateException("Class CSGradMath not found"));

        MethodDeclaration addMethod = clazz.getMethodsByName("Add").stream().findFirst()
                .orElseThrow(() -> new IllegalStateException("Method Add not found"));
        fixAddByInsertingSumAssignment(addMethod);

        MethodDeclaration subMethod = clazz.getMethodsByName("Subtract").stream().findFirst()
                .orElseThrow(() -> new IllegalStateException("Method Subtract not found"));
        fixSubtractByRemovingDecrement(subMethod);

        System.out.println(cu.toString());

        Path outPath = inputPath.getParent().resolve("CSGradMath.fixed.java");
        Files.writeString(outPath, cu.toString());
        System.err.println("Wrote fixed file: " + outPath);
    }

    private static void fixAddByInsertingSumAssignment(MethodDeclaration addMethod) {
        BlockStmt body = addMethod.getBody().orElseThrow();
        NodeList<Statement> stmts = body.getStatements();

        int declIndex = -1;
        for (int i = 0; i < stmts.size(); i++) {
            Statement s = stmts.get(i);
            if (s.isExpressionStmt() && s.asExpressionStmt().getExpression().isVariableDeclarationExpr()) {
                var vde = s.asExpressionStmt().getExpression().asVariableDeclarationExpr();
                if (vde.getVariables().size() == 1 && vde.getVariable(0).getNameAsString().equals("sum")) {
                    declIndex = i;
                    break;
                }
            }
        }
        if (declIndex == -1) throw new IllegalStateException("No 'int sum = ...;' in Add");

        NameExpr sumName = new NameExpr("sum");
        BinaryExpr aPlusB = new BinaryExpr(new NameExpr("a"), new NameExpr("b"), BinaryExpr.Operator.PLUS);
        AssignExpr assignSum = new AssignExpr(sumName, aPlusB, AssignExpr.Operator.ASSIGN);
        stmts.add(declIndex + 1, new ExpressionStmt(assignSum));
    }

    private static void fixSubtractByRemovingDecrement(MethodDeclaration subMethod) {
        BlockStmt body = subMethod.getBody().orElseThrow();
        NodeList<Statement> stmts = body.getStatements();
        int removeIndex = -1;

        for (int i = 0; i < stmts.size(); i++) {
            Statement s = stmts.get(i);
            if (s.isExpressionStmt()) {
                Expression expr = s.asExpressionStmt().getExpression();
                if (expr.isAssignExpr()) {
                    AssignExpr assign = expr.asAssignExpr();
                    if (assign.getTarget().isNameExpr()
                            && assign.getTarget().asNameExpr().getNameAsString().equals("ans")
                            && assign.getValue().isBinaryExpr()) {
                        BinaryExpr rhs = assign.getValue().asBinaryExpr();
                        if (rhs.getOperator() == BinaryExpr.Operator.MINUS
                                && rhs.getLeft().isNameExpr()
                                && rhs.getLeft().asNameExpr().getNameAsString().equals("ans")
                                && rhs.getRight().isIntegerLiteralExpr()
                                && rhs.getRight().asIntegerLiteralExpr().asInt() == 1) {
                            removeIndex = i;
                            break;
                        }
                    }
                }
            }
        }
        if (removeIndex == -1) throw new IllegalStateException("No 'ans = ans - 1;' found");
        stmts.remove(removeIndex);
    }
}
