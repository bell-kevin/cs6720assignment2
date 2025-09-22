<a name="readme-top"></a>

# 

Assignment - Code Coverage and Mutation
Due: Wed Sep 24, 2025 11:59pmDue: Wed Sep 24, 2025 11:59pm
Ungraded, 100 Possible Points100 Points Possible
Attempt
In Progress
NEXT UP: Submit Assignment
Unlimited Attempts Allowed
Available: Aug 26, 2025 12:00am until Sep 26, 2025 11:59pmAvailable: Aug 26, 2025 12:00am until Sep 26, 2025 11:59pm

 

I discussed this assignment during the class on 09/15 and 09/17. I updated the deadline. 

Please don't start working on the assignment until I discuss it in class. 

Based on observations from the previous semester, I am planning to change the assignment. 

Please wait for further instructions. 

In future assignments, we will do fault localization at the method level. To detect if our test covers a particular method, we will inject a statement at the beginning of our method that will print a UUID/GUID when that method is covered by a test. 

In this practice assignment, you will add those statements to each method in your class under consideration. 

Then you will run each test individually and collect the information and build a spectrum. 

 

You can follow the steps like these to build the txt files with individual test names and the methods associated with it. 

I am providing instructions for UrlValidator.java and UrlValidatorTest.java. You can follow the same instructions for C# code. 

Inject a bug in UrlValidator.java. You can change a condition, change a boolean variable from true to false or from false to true to remove a statement such that program will still continue to compile. You should create the bug such that one or more unit tests in UrlValidatorTest.Java should fail. 

 

Now inject a line as first line in each method of UrlValidator.Java. 

So if the method is m1(), the first statement will be something like this:

m1(){

    // The first statement will append a GUID to a file located on your machine. 

// Note: the method name below is not accurate, please find out correct method to do the same. 

    System.IO.File.AppendOnNewLine('C:/Temp'/temp.txt, '12345-12345-12345-12345') // append a GUID into a file, GUID will help us to find out the method. 

   // rest of the statements of the method 

} 

Do this for all the methods. 

Run test T1, it will add a list of GUID like 

12345-12345-12345

23456-23456-23456

98765-98765-98765

Change the file name to T1.Txt and add a line at the end PASS or FAIL based on the test passed or not. 

 

So when you finish running all the tests, you will have files like T1.txt, T2.txt, T3.txt ..........

We will use these files in next assignment to calculate suspiciousness of each method to see if the algorithm detect the method that has fault. 

--------------------------------------------------------------------------------------------------------------------------
== We're Using GitHub Under Protest ==

This project is currently hosted on GitHub.  This is not ideal; GitHub is a
proprietary, trade-secret system that is not Free and Open Souce Software
(FOSS).  We are deeply concerned about using a proprietary system like GitHub
to develop our FOSS project. I have a [website](https://bellKevin.me) where the
project contributors are actively discussing how we can move away from GitHub
in the long term.  We urge you to read about the [Give up GitHub](https://GiveUpGitHub.org) campaign 
from [the Software Freedom Conservancy](https://sfconservancy.org) to understand some of the reasons why GitHub is not 
a good place to host FOSS projects.

If you are a contributor who personally has already quit using GitHub, please
email me at **bellKevin@pm.me** for how to send us contributions without
using GitHub directly.

Any use of this project's code by GitHub Copilot, past or present, is done
without our permission.  We do not consent to GitHub's use of this project's
code in Copilot.

![Logo of the GiveUpGitHub campaign](https://sfconservancy.org/img/GiveUpGitHub.png)

<p align="right"><a href="#readme-top">back to top</a></p>
