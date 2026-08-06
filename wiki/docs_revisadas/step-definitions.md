# Step Definitions

A step definition's *expression* can either be a [Regular Expression](https://en.wikipedia.org/wiki/Regular_expression) or a [Cucumber Expression](https://cucumber.io/docs/cucumber/cucumber-expressions). The examples in this section use Cucumber Expressions. If you prefer to use Regular Expressions, each capture group from the match will be passed as arguments to the step definition's method.

```java
@Given("I have {int} cukes in my belly")
public void i_have_n_cukes_in_my_belly(int cukes) {
}
```

If the capture group expression is identical to one of the registered [parameter types](https://cucumber.io/docs/cucumber/cucumber-expressions#parameter-types)'s `regexp`, the captured string will be transformed before it is passed to the step definition's method. In the example above, the `cukes` argument will be an integer, because the built-in `int` parameter type's `regexp` is `\d+`.

---

## Expressions

A step definition's *expression* can either be a [Regular Expression](https://en.wikipedia.org/wiki/Regular_expression) or a [Cucumber Expression](https://cucumber.io/docs/cucumber/cucumber-expressions). The examples in this section use Cucumber Expressions. If you prefer to use Regular Expressions, each capture group from the match will be passed as arguments to the step definition's method.

```java
@Given("I have {int} cukes in my belly")
public void i_have_n_cukes_in_my_belly(int cukes) {
}
```

If the capture group expression is identical to one of the registered [parameter types](https://cucumber.io/docs/cucumber/cucumber-expressions#parameter-types)'s `regexp`, the captured string will be transformed before it is passed to the step definition's method. In the example above, the `cukes` argument will be an integer, because the built-in `int` parameter type's `regexp` is `\d+`.