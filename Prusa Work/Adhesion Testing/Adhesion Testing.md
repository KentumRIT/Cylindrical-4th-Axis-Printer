# Experimental Aim
We will investigate how various 3D printing parameters affect the strength of plastic adhesion to the braided mesh substrate in our cylindrical FFF printing setup.

# Experimental Notes
## Inititial Factors
We first made a list of all controllable factors we thought would have an effect on adhesion strength through intuition and literature review. Our initial thoughts are listed below:

| Factor                                              | Lit Review Findings                                                                                                | Are We Testing This Parameter                                                                                                                                                                                                                                                                                                                                                                   | Anticipated Interactions | Anticipated Main Effect                                                                                                                                                                                                                                     | Anticipated Range | Anticipated Levels          |
|-----------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-----------------------------|
| **Printing Temperature:** Temp defined for first layer, with second layer taking the mid-point between the first layer temp and the standard printing temp (220 C) | Linear effect with higher temperatures yielding stronger adhesion                                                  | **Yes** Although all literature review data suggests higher temperatures yield stronger adhesion, two factor interactions are likely to be significant with this parameter.                                                                                                                                                                                                                     |                          | **Linear** Higher temp = stronger adhesion                                                                                                                                                                                                                  | 190 - 280 C       | **2** (Linear)              |
| **Ironing:** Number of passes over the first layer without extrusion                                             | N/A                                                                                                                | **Yes** It would be nice if we could get good adhesion without this parameter, as it requires G-code manipulation so raises the barrier to entry for this fabrication. However, through manual testing it seems nearly essential to getting good results.                                                                                                                                       |                          | **Linear or Saturating** More ironing passes = stronger adhesion with weakening effect from more passes                                                                                                                                                     | 0 - 2 repeats     | **2** (Linear/Saturating)   |
| **Ironing Speed:** Move speed for ironing moves                                       | N/A                                                                                                                | **No** We haven't modified this yet, and we don't have data from prior literature to support that this matters. However, it makes sense that we'd want the plastic to be exposed to the nozzle during ironing for longer to get better adhesion.                                                                                                                                                |                          | **Linear or Saturating** More time under the nozzle during ironing will increase strength up until complete plastic infiltration                                                                                                                            |                   | **2-5** (Linear/Saturating) |
| **Printing Speed:** Speed defined using a multiplier of the standard print speed settings. Defined for first layer, with second layer taking the mid-point between the first layer speed and 1.                                         | Quadratic effect with peak adhesion strength at a medium speed                                                     | **Yes** The effect was significant, but weak in the paper we found. However, I feel like this is one of the most obvious parameters to test so it might raise questions if we don't test it.                                                                                                                                                                                                    |                          | **Quadratic** Peak strength at some medium speed                                                                                                                                                                                                            | 0.2 - 2.0      | **3** (Quadratic)           |
| **First Layer Z Offset:** Z distance from the *mandrel* for printing to start                                | Starting at low value, increasing offset increases strength up to a point, and then strength falls saturating to 0 | **Yes** Prior literature shows a huge effect and our manual testing shows inconsistent results that likely come from Z offset deviations between samples.                                                                                                                                                                                                                                       |                          | **Quadratic saturating** Initially higher Z offset increases strength up to max strength then it decreases strength saturating to 0                                                                                                                         | -0.30 - 0.8 mm     | **3** (Saturating)          |
| **First Layers Height:** Z distance between layers 1 & 2 and 2 & 3 (all other layers at standard Z distance)                                        | Smaller layer heights yield stronger adhesion                                                                      | **No** We see from prior literature that smaller layer heights (0.1 mm) yield better adhesion than thicker layers (0.3 mm). However, it seems reasonable to suspect that this is caused by an ironing effect created by thinner layers, where  the second layer irons the first into the mesh during printing. Since we are studying the effects of ironing, we can likely drop this parameter. |                          | **Linear or Saturating** The paper that tested this parameter only tested 2 data points which showed a significant linear effect. However, it seems reasonable to expect the ironing effect created by smaller layer height to saturate with thicker layers |                   | **2-5** (Linear/Saturating) |
| **First Layer Flow % (Extrusion Multiplier):** Multiplier on positive extrusions for printing moves in the first layer   | N/A                                                                                                                | **Yes** There's no other parameter that affects the amount of extrusion on the first layer(s). Speed and layer height are both compensated for by less extrusion in the slicer.                                                                                                                                                                                                                 |                          | **Linear** More plastic will increase infiltration of the mesh but also the attachment area, thus increasing strength                                                                                                                                       | 100 - 200%        | **2** (Linear)              |
| **Mesh Coating:** Chemical coating of the polyester mesh to increase adhesion                                        | PLA dissolved in acetone was shown to increase adhesion strength                                                   | **No** Unless we *need* to do this, it seems too much work, which would lower the accessibility (and therefore impact) of our fabrication method.                                                                                                                                                                                                                                               |                          | **Unknown**                                                                                                                                                                                                                                                 |                   | **3-5** (Unknown)           |
| **Printed Material:** Extrudate material for printing                                    | TPU and CoPE had better adhesion than PLA                                                                          | **No For Now** PLA has desirable material properties (it is quite stiff compared to other plastics), but the effect with TPU in particular was very strong in prior literature.                                                                                                                                                                                                                 |                          | **N/A**                                                                                                                                                                                                                                                     |                   | **3** (PLA, CoPE, TPU)      |
| **Mesh Neutral Diameter:** Advertized minimum diameter of the mesh (1/4" in our case)                               | N/A                                                                                                                | **No** A wider mesh may have larger pores, which would likely have an effect on attachment strength. We also do want to print on smaller mesh in the future. However, it would be a lot of work to test this (designing new mandrel mounts and buying new mandrel hardware).                                                                                                                    |                          | **Quadratic** Sparser meshes have better attachment strength due to better plastic infiltration up to a point, but then weakness from fewer mesh strands takes over                                                                                         |                   | **3** (Quadratic)           |
| **Mandrel OD During Printing:** Outer diameter of the mandrel on which we're printing                          | N/A                                                                                                                | **No** Printing on a mandrel larger than the mesh neutral diameter makes you lose range of motion in an actuator, so I don't think we'd want to do this even if it made adhesion better.                                                                                                                                                                                                        |                          | **Quadratic** Expect 45 deg mesh angle to be optimal                                                                                                                                                                                                        |                   | **3** (Quadratic)           |
| **Mandrel OD During Testing:** Outer diameter of the mandrel used to support the mesh during testing                           | N/A                                                                                                                | **No** The permanently attached regions restrict mesh expansion, so there is a limited range of diameters we can test. This is also just changing boundary conditions, not directly related to fabrication.                                                                                                                                                                                     |                          | **Unknown**                                                                                                                                                                                                                                                 |                   | **3-5** (Unknown)           |
| **Attachment Region Width:** Width of the printed object at the first layer (width is measured perpendicular to the mandrel axis)                             | N/A                                                                                                                | **Not yet** We can use this metric to demonstrate a primary benefit of 4th axis printing, but we should find optimal *print* parameters before looking into print geometry                                                                                                                                                                                                                                                                                                  |                          | **Saturating** On the Prusa, the nozzle gets further from and less normal to the mandrel surface as width increases, reducing the benefit of extra width                                                                                                    | 2 - 6 mm          | **2** (Saturating)          |
| **Attachment Region Length:** Length of the printed object at the first layer (length is measured parallel to the mandrel axis)                            | N/A                                                                                                                | **No** The size of the attachment region will definitely affect its strength, but that's so obvious maybe it's not worth testing.                                                                                                                                                                                                                                                               |                          | **Linear** We originally expected to see a 'stepped' response where adhesion surfaces get stronger very rapidly as they touch another mesh strand, but I don't think that will happen because the mesh won't be in the exact same position sample to sample |                   | **2-3** (Linear)            |

## Factor Level Characterization
### Purpose
Before running any study of the above parameters, we need to determine reasonable ranges for each factor that will define our study space. It's important that prints don't fail during a study, as we can't measure the failure force (the response variable) for those samples.

### Initial testing
**Methods**
For each factor, we divided the *anticipated range* in the above table into six evenly-spaced levels, one for each mandrel in our setup (randomly assigned). We record the lowest and highest values for each parameter that don't cause total print failure.

Because we don't want *any* prints to fail during testing, we intentionally pick the worst-performing value of all previously-tested factors when testing subsequent factors. For example, if we find that 210 C is the lowest temperature that can create successful prints, then we keep temperature at 210 C for the rest of the factors as we test them. This becomes an iterative process, where we cycle from temperature, to ironing, to speed, etc. back to temperature and through the list again, shrinking our process window each time. This iteration will end when we've made it a full cycle with no changes needed

At the start of testing, before we've tested each factor, we pick the center point of the range of each other factor (ironing rounded down). For the first go-around, if no prints in the range fail, we immediately test that parameter again outside of the range previously tested. We repeat this until either a hardware limit is reached, the print fails, or some reasonable limit is reached (i.e. if 0 ironing is successful, it's unlikely any amount of ironing will cause failure, so we cap this parameter at 3 passes). If all prints in the range fail, we either reduce the range of the previously tested parameter or move on to the next parameter.

"Failing" here means that the plastic comes off the mesh when trying to remove the mesh from the mandrel. This includes "spaghetti" prints that never manage to connect to the mesh, but doesn't include "ugly" prints that stay on the mesh. "Failing" can also happen if the printer crashes as a result of poorly chosen print parameters (i.e. if z offset was chosen to be -1 mm the nozzle would likely crash into the mandrel).

**Results**
- Increasing print temperature improved adhesion strength
- Increasing ironing passes improved adhesion strength
- Decreasing print speed improved ahdhesion strength
- Decreasing Z offset improved ahdhesion strength
- Increasing flow multiplier improved ahdhesion strength
- Z offset seems to be the most sensitive parameter

### Final Testing
**Methods**
From initial testing, we learned the 'bad' directions for each parameter (e.g. lower printing temperature yields worse outcomes). We can bound each parameter on the 'bad' side by the standard printing parameters; there's no reason to choose parameter combinations worse than the standard printing parameters.

We also suspect from initial testing that Z offset is the most sensitive parameter. Thus, we start by testing a range of Z offsets and observe the feasible region. Then, if the feasible region is too small, we improve all the other parameters (except for ironing passes) by a small increment and test again. This is repeated until the feasible region for Z offset is sufficiently large. I did not improve ironing passes as a factor here because it only has 3 levels (0, 1, 2) and I didn't want to lose resolution there.

There are 3 potential outcomes for a sample in this test:
- High pass: Print is attached well enough along its entire length that I can't rip it off the mesh with my fingers
- Low pass: When I rip the print off the underlying mesh, there are at least 4 strands of mesh pulled out of the mesh
- Failure: Not high or low pass

Notice that the failure condition is more strict here than in the initial testing.

**Results**
- Print temperature: 240 - 280C
- Ironing: 0 - 2 passes
- Print speed multiplier: 0.2 - 0.7
- Z offset: 0.20 - 0.30 mm
- Flow multiplier: 1.5 - 2.0
We threw out Z offsets below 0.2 mm even though they passed because they caused substantial deflection of the mandrel during printing. If we printed in this manner, then results would be much less transferable to other machines, as mandrel stiffness would affect print quality.


### Print Settings
Printing G-code is generated first using the Prusa slicer version 2.9.6 with the following settings:
- Print settings: 0.20mm SPEED
- Filament: "Mandrel PLA"
- Supports: For support enforcers only
- Infill: 15%
- No Brim
- Printer: "Mandrel Printing"

"Mandrel PLA" is a user-defined filament based off "Generic PLA" settings with bed temp set to 0 because we're not using the heated bed.

"Mandrel Printing" is a user-defined printer based off of the "Original Prusa XL - 5T Input Shaper 0.4 nozzle". We've changed the custom start G-code to enable mesh bed leveling across the mandrels; see [Start G-code.txt](../PrusaGcodeEditing/Start%20G-code.txt) for details. We've also turned off "Supports binary G-code", so that outputs will be in ASCII ".gcode" format.

The Prusa slicer output is then sent through our [G-code editing script](../PrusaGcodeEditing/scripts/MultiFileEditor.py), which updates all tested parameters to their test values.

### Printed Geometry
A 30mm long, 5mm wide, 2mm high bar centered on each mandrel in X and Y.

### Experimental Notes
See the [Excel sheet](/Parameter%20Sweep%20Testing/Parameter%20Sweep%20Results.xlsx) for details.

## Center Point Variance Testing
### Purpose
We need a good estimation of our process variance to size our future studies to appropriate statistical power. We only need to extract the process variance (not mandrel-to-mandrel variation) because mandrel number will be included as a blocking variable in future studies.

### Methods
**ADMET Testing**
- Mesh placed all the way down to the end of the rod for testing on ADMET
- Samples secured to rod for ADMET shear testing using 4 hose clamps, 2 on either end tightened using the makita hand drill to clutch setting 1 for consistency
- The rod is not straightened using the end nut on the ADMET connector; it's allowed to swing slightly
- Clamp was balanced with a plastic piece in the other end of the jaw of equal thickness (width) to the tested piece
- Load cell zeroed after clamp closed just before testing using "Shear Test to Failure"
- Samples tested to failure, with peak load as the recorded parameter (though full profiles are recorded as well)
- 18 samples total, 3 per mandrel

**Statistical Analysis**
Looking at our results, we model using oneway ANOVA:

$SST = SSM + SSE$

Here, $SSE$ represents the total error in our model not attributable to mandrel-to-mandrel deviation and is equal to:

$SSE = \sum_{i=1}^{6} \sum_{j=1}^{3} (y_{ij} - \hat{y}_i)^2$

Where $y_{ij}$ represents the adhesion strength of the $j^{th}$ print on mandrel $i$, and $\hat{y}_i$ represents the group mean for mandrel $i$. We can use this to calculate the mean square error:

$MSE = \frac{SSE}{df_E}$

Here, $df_E$ reprsents the degrees of freedom of the error, which is equal to the number of samples $18$ minus the number of mandrels $6$, or $12$.

<br>
We can also use this testing to estimate the average size of the mandrel-to-mandrel effect:

$RMS = \sqrt{\frac{1}{6}\sum_{i=1}^6(\hat{y}_i-\bar{y})^2}$

Where $\bar{y}$ represents the average of all samples, our estimate of the population mean.

### Results
The mean square error of the process was $187.9832 \text{ lbs}^2$, which gives an RMSE of $13.71069 \text{ lbs}$.

The average RMS associated with the effect of mandrel choice was $12.198 \text{ lbs}$.

The overall average measured ahesion strength was $78.181 \text{ lbs}$

### Print Settings
Same as [factor level characterization](#print-settings)

### Printed Geometry
A 30mm long, 5mm wide, 15mm high bar centered on each mandrel in X and Y

### Experimental Notes
Same file as [Factor Level Characterization](#factor-level-characterization).

## Adhesion Strength Optimization Study
### Purpose
Identify optimal printing parameters for our process specifically, and identify significant trends that could inform print parameters for other processes

### Methods
**Chosen Statistical Structure**
60 freely chosen points, 12 repeats, and 18 center points from [variance testing](#center-point-variance-testing) for a total of 90 samples


**JMP Process**
*Sample Size Estimation*:
In JMP's Custom Design tool,
1) Set optimality criterion to I-optimal.
2) Add response (adhesion strength) and factors (tested printing parameters).
3) Decide on the number of samples to try (should be divisible by 6 and 60 minimum for our set of parameters).
4) Add mandrel as a blocking factor with runs per block equal to the number of samples / 6.
5) Add all quadratic RSM terms to model (main effects, 2FI, and 2nd order terms) except for the 2nd order term in printing temperature
6) Hold center points at 18 and replicate runs to 12 and enter the previously-decided total number of runs. The blocking factor (mandrel) should now have 6 levels.
7) Make design, and under power analysis fill in the anticipated RSME using the [previously calculated value](#results). We assume a minimum effect size of 10 lbs, as this is on the same order as the average mandrel effect from the mean and is roughly 10% of the average measured adhesion strength, which aligns with [NIST guidelines](https://www.itl.nist.gov/div898/handbook/pri/section5/pri5972.htm).
8) We want to achieve at least 0.8 statistical power - the interdisciplinary standard minimum according to the [literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC7425741/). However, we will lose some statistical power in the next step, so we aim instead for 0.85 as the target minimum in this step. Repeat steps 3-7 until sufficient power has been achieved.

Power analysis for selected experimental design:
![Power Analysis Results 1](/Optimization%20Testing/Power%20Analysis%201.png)

*Experiment Construction*
We will use the 18 center points from [variance testing](#center-point-variance-testing) as our center points for this study, so there's no need to generate a study that includes these points. Instead, we generate a study with 60 freely chosen points, 12 repeats, and 0 center points; we will concatenate the 18 center points onto this data set for final analysis. We lose some statistical power because the design tool did not "see" our previously-collected center points. Below is the statistical power of the concatenated design:
![Power Analysis Results 2](/Optimization%20Testing/Power%20Analysis%202.png)

**Run Construction**
Each run should have 6 mandrels to not waste time, so runs were taken from mandrel-order in JMP and re-arranged with run 1 having the first run of each mandrel from jump, run 2 having the second run of each mandrel, etc. This [file](/Optimization%20Testing/I%20Optimal%20Design%20No%20Centerpoints.jmp) shows the resulting design.

**ADMET Testing**
Printing and ADMET testing were carried out in the same manner as in [midpoint variance testing](#midpoint-variance-testing). With the following modifications:
- Starting with run 8 sample 3, pictures were taken of the mesh after plastic detachment
    - Before run 16 sample 3, when the plastic sample was still attached to the mesh after the ADMET program stopped, I sheared the plastic off the mesh by hand. After 16-3, I used the manual jog on the ADMET to shear the plastic off the mesh at 20 in/min. The first sample for which this was relevant was 16-6, for which I did not observe any qualitative difference between manually-sheared samples.


### Results
This [Minitab article](https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/doe/how-to/response-surface/analyze-response-surface-design/interpret-the-results/key-results/) explains how to analyze many of the key results presented here.

**Model Overview**
Main take-aways:
- Higher temperature decreases the impact of all other factors except speed
- Higher temperatures yield worse outcomes, which is very unexpected
- Speed has significant curvature, which was also observed in prior literature 3D printing on textiles
- Flow does seem to have a saturating effect, though its curvature isn't significant (boarderline though)
- Ironing has very little effect

![prediction profiler](/Optimization%20Testing/Final%20Model%20JMP%20Results/Full%20Model%20-%20Prediction%20Profiler.png)
![interaction profiles](/Optimization%20Testing/Final%20Model%20JMP%20Results/Full%20Model%20-%20Interaction%20Profiles.png)
![effect summary](/Optimization%20Testing/Final%20Model%20JMP%20Results/Effect%20Significance%20-%20Effect%20Summary.png)

**Model Validation**
*[Model Significance](https://community.jmp.com/t5/Discussions/how-to-read-actual-by-predicted-plot/td-p/390471)*
Looking at our actual by predicted plot, we see the 95% CI (red region) does not contain the null hypothesis (blue) except for at the model intercept. This indicates at least one significant effect in our model. This is effectively the same as identifying a significant ANOVA prob > F, which we have here below 0.0001.
![actual by predicted plot](/Optimization%20Testing/Final%20Model%20JMP%20Results/Model%20Significance%20-%20Actual%20by%20Predicted.png)
![ANOVA analysis](/Optimization%20Testing/Final%20Model%20JMP%20Results/Model%20Significance%20-%20ANOVA.png)



*[Lack of Fit](https://www.statease.com/blog/understanding-lack-of-fit-when-to-worry/)*
Our lack of fit test shows error in model prediction (lack of fit MSE) is very close to our pure error term, inidcated by an F ratio close to 1. This means that deviation within our model is nearly entirely explained by pure error, which indicates a well-fit model. This is supported by no significant lack of fit, as the "Prob > F" is not less than 0.05. 
![lack of fit](/Optimization%20Testing/Final%20Model%20JMP%20Results/Lack%20of%20Fit%20-%20%20Lack%20of%20Fit.png)



*[Residual Analysis](https://support.minitab.com/en-us/minitab/help-and-how-to/statistical-modeling/doe/how-to/response-surface/analyze-response-surface-design/interpret-the-results/key-results/)*
Looking first at our residuals by predicted value, points appear roughly evenly distributed around 0, indicating unbiased error. There is no clear linear trend in variance (the residuals do not expand or contract with increasing predicted value). Something to note, however, is that the variance seems to increase around an expected value ranging ~70-85 lbs, which may indicate heteroscedasticity; I won't worry about this for now. See also this [blog](https://danieljhocking.wordpress.com/2011/07/18/model-validation-interpreting-residual-plots/) for description in analysis and this [forum post](https://community.jmp.com/t5/Discussions/Test-for-homo-heteroscedacity-in-JMP/td-p/7737?utm_source=chatgpt.com) for a description of heteroscedasticity test implementation in JMP.
![residual by predicted](/Optimization%20Testing/Final%20Model%20JMP%20Results/Residual%20Analysis%20-%20Residual%20by%20Predicted.png)


We now look to the residuals by run order. Like with residuals by predicted values, points appear randomly distributed around 0, which indicates no autocorrelation. The Durbin-Watson test confirms this, with no significant finding and a value of 1.89 (2 is optimal). Looking at variance, there is no clear trend of increasing or decreasing variance across run order.

Studentized residuals show 5 points outside the -2 to +2 range, indicating potential outliers. None of these samples had process deviations caught by the tester. For now, we note that these points are potential outliers, but do not exclude them without stronger evidence.
![residual by row](/Optimization%20Testing/Final%20Model%20JMP%20Results/Residual%20Analysis%20-%20Residual%20by%20Row.png)
![durbin-watson](/Optimization%20Testing/Final%20Model%20JMP%20Results/Residual%20Analysis%20-%20Durbin-Watson.png)
![studentized residuals](/Optimization%20Testing/Final%20Model%20JMP%20Results/Residual%20Analysis%20-%20Studentized%20Residuals.png)

**[Model Reduction](https://www.researchgate.net/publication/338904251_Response_surface_models_To_reduce_or_not_to_reduce)**
*Effect Analysis*
We saw before that our model as a whole contains at least one significant term, so now we now look to the effect summary of our individual model terms. We see seven terms significant to $\alpha = 0.05$: temperature, flow, temperature * z offset, z offset, mandrel, speed curvature, and temperature * flow.

Seven out of 20, or 35% of model terms are insignificant at $\alpha  = 0.05$. Based on this [study](https://www.researchgate.net/publication/338904251_Response_surface_models_To_reduce_or_not_to_reduce), using the full second order model when more than half of the model terms are insignificant tends to reduce model predictive power. Given our five factors and the high percentage of insignificant terms, model reduction should be done by p-value. We throw out all terms with $p > 0.05$, without regard for term heredity (so speed multiplier will not show up, but its curvature will). Keep in mind, that this is only done to get a more accurate estimate of the optimal point; the significance terms and model analysis of the full second order model should be referenced when looking at model validity. The model presented here then is a representation only of what we can be confident to 95% (99.3% actually) in.
![prediction profiler](/Optimization%20Testing/Final%20Model%20JMP%20Results/Reduced%20Model%20-%20Prediction%20Profiler.png)
![interaction profiles](/Optimization%20Testing/Final%20Model%20JMP%20Results/Reduced%20Model%20-%20Interaction%20Profiles.png)

The optimal predicted adhesion strength for the full model is $116.28 \pm 13.6161 \text{ lbs}$ and is $113.99 \pm 8.7593 \text{ lbs}$ for the reduced model. The smaller confidence interval is expected for the reduced model. The prediction profiles for both are showed below (in order):
![full model optimal predicted profiles](/Optimization%20Testing/Final%20Model%20JMP%20Results/Full%20Model%20-%20Optimal%20Prediction.png)
![reduced model optimal predicted profiles](/Optimization%20Testing/Final%20Model%20JMP%20Results/Reduced%20Model%20-%20Optimal%20Prediction.png)


**Optimal Point**
Given the lack of effect from ironing, it makes sense to exclude it from future experimentation, as it increses print time and G-code complexity. Thus, the optimal parameters we arrive at are:
- Temp: 240 C
- Z offset: 0.2 mm
- Flow multiplier: 2
- Speed multiplier: 0.45
- Ironing passes: 0

All factors except for speed are at one bound of their tested domains. This implies that adhesion strength could be futher improved by expanding the tested parameters. However, we will not do this here for a few reasons:
1) During [factor level characterization](#initial-testing), we saw that print temperatures around and below 220 C caused print failure, so decreasing beyond 240 C will likely hurt us.
2) Again, during [factor level characterization](#final-testing), we found that Z offsets below 0.2 mm caused deflection of the mandrel during printing, which would significantly increase mandrel-to-mandrel and setup-to-setup variation in part quality. Thus, 0.2 mm will be our minimum here.
3) While the term wasn't significant, our full model demonstrates curvature in the flow multiplier term with its effect decreasing at higher values. We have good physical reason to believe this will happen as well: there is only so much space between the mesh strands so once we're extruding that amount any extra will not help. Additionally, the more we over-extrude the first layer, the worse our print geometric fidelity will be. We don't want to adhere to unintended regions of the mesh due to plastic 'squeeze out'. Thus, a cap of 2.0 for flow multiplier makes sense.

### Print Settings
Same as [factor level characterization](#print-settings)

### Printed Geometry
Same as [variance testing](#printed-geometry-1)

### Experimental Notes
See this [file](/Optimization%20Testing/Optimal%20Design%20Runs.xlsx).

## Adhesion Strength Model Verification
### Purpose
The optimal point identified by the model developed during [adhesion strength optimization](#results-2) has not been directly tested. We test the optimal point then without adding it to our model to validate the model's results and get an experimental estimate of the adhesion strength at optimal parameters.

### Methods & Results
An average of 12 runs (6 per mandrel) at optimal parameters showed an average adhesion strength of $107.911 \text{ lbs}$ with a standard deviation of $19.615 \text { lbs}$. A T-test showed no significant deviation between the measured optimal points and the model's predicted mean of $113.99 \text{ lbs}$; the two-tail p-value was 0.3060. This data verifies model accuracy at least in the optimal domain.
![T-test statistics](/Optimization%20Testing/Final%20Model%20JMP%20Results/Verification%20-%20T%20Test.png)

I also printed samples to get images of the attachment region. Samples were randomly distributed across mandrel:
- 2 samples @ optimal setpoints from [adhesion strength optimization](#results-2)
- 2 samples @ worst setpoints from full model
    - print temp: 280 C
    - print speed: 0.2
    - Z offset: 0.2
    - Flow multiplier: 1.5
    - Ironing: 2 passes
- samples @ normal printing conditions except Z offset, which comes from [parameter sweep testing](#experimental-notes)
    - print temp: 220 C
    - print speed: 1.0
    - Z offset: 0.2
    - Flow multiplier: 1.0
    - Ironing: 0 passes

### Print Settings
Same as [factor level characterization](#print-settings)

### Printed Geometry
Same as [variance testing](#printed-geometry-1)

### Experimental Notes
Same as [adhesion strength optimization](#experimental-notes-2)

## Investigating Mesh Failure
### Initial Observations & Data Collection
In the prior [adhesion strength experiment](#adhesion-strength-optimization-study), we noticed that there were two distinct failure modes for our samples: either the plastic would break off the mesh or the mesh itself would tear. Starting with run 8 sample 3, we imaged the mesh on the mandrel after breaking. If the test stopped due to low force before the plastic was fully removed from the mesh, we would manually jog the ADMET until the sample was removed so that the break would be indicative of the testing conditions. We then went back through the images and matched each sample for which we had a picture to its point of failure: plastic or mesh.

### Statistical Analysis
All of JMP's test for unequal variances (O'Brien[.5], Brown-Forsythe, Levene, Bartlett, and 2-sided F test) showed a significant difference between failure modalities (CHECK THIS BECAUSE THIS IS DONE ACROSS ALL PRINTING PARAMETERS SO THERE'S AN EFFECT THERE TOO). The mesh breaking showed significantly less variance than the plastic breaking. We used the Welch's test for equal means because our group standard deviations are not equal, which concluded that the plastic failure mode is significantly stronger than the mesh failure mode. The mesh transfers the testing load every test, not just in tests where the mesh failed first. Thus, we expect that the mesh is weaker than typical in tests where the mesh failed first.

We then investigated causes for the mesh weakening. Logistic fit of failure modality against main effects (print temperature, speed, etc.) showed significant impact only from temperature, however the parameter estimate was unstable. This unstable parameter estimate was explained by quasi-complete seperation between print temperature and failure modality, this we ran Fisher's exact test, which also showed significance. Out of 58 samples, all 280 C samples (100%) failed mesh-first and only two 240 C samples (6.7%) failed mesh-first. There is a very strong correlation between print temperature and failure mode, and thus a likely correlation between print temperature and mesh strength.

### Investigation of Print Temperature on Mesh
We investigated samples printed at 280, 240, and 220 C (two each) and found that the samples printed at 280 C had melted the mesh. This is a plausible causal link between print temperature and mesh strength. This explains why we saw negative impact of print temperature on adhesion strenght and also explains why we saw in our [full model](#results-1) that increasing print temperature reduced the effectiveness of decreased speed, decreased Z offset, increased flow, and increased ironing; at high temperatures all of these processes just further contribute to the melting & weakening of the mesh. It doesn't matter how good our plastic penetration into the mesh is if we weaken the mesh around the edges of the plastic part (right where stress concentration happens during testing). This conclusion is supported by [previous studies](https://www.researchgate.net/publication/321228371_Effect_of_3D_printing_on_textile_fabric), which print below the melting point of the textile they're printing on and find instead that increasing temperature is beneficial.

## Mesh Adhesion at Lower Temperature
### Selecting Design Terms
Knowing now that failure mode is correlated with printing temperature, we re-model the data collected in the higher temperature [adhesion study](#adhesion-strength-optimization-study) to include curvature for print temperature (now a full second order RSM). This shows a different set of significant model terms than our previous results; in the original model (no curvature in temperature response), we see significance in:
- Temp
- Flow
- Temp * Z offset
- Z offset
- Mandrel
- Speed * Speed
- Temp * Flow

In the full 2nd order RSM, we see significance in:
- Temp
- Flow
- Temp * Z offset
- Z offset
- Mandrel
- Temp * Flow
- Temp * Temp
- Speed * Speed

When modeling the full RSM, curvature in temperature seems to take the place of curvature in print speed, which suggests these terms may be confounded. JMP reports a correlation between these two terms of 0.4910 (from the color map on correlations). JMP's alias matrix reports that temp^2 is most highly aliased with ironing^2, flow^2, speed^2, and z offset^2 (all other 2nd order terms), with values of 0.154, 0.155, 0.166, and 0.170 respectively. We expect print temperature to have significant curvature in the domain we investigated, and so we should expect potentially significant bias on each of these terms in the model.

Because we conclude that there may be significant bias between the designed 2nd order terms and the undesigned term (temp^2), we cannot be certain which of the partially-confounded terms will remain significant in further study. Thus, we combine significant terms from models both including and excluding temp^2, yielding:
- Temp
- Flow
- Z offset
- Mandrel
- Temp * Z offset
- Temp * Flow
- Temp * Temp
- Speed * Speed

Extending significance to p < 0.10 for both models to be sure 'almost-significant' effects are still considered adds the term:
- Flow * Flow

Finally, including terms from strong hierarchy yields:
- Temp
- Flow
- Z offset
- Speed
- Mandrel
- Temp * Z offset
- Temp * Flow
- Temp * Temp
- Speed * Speed
- Flow * Flow

### Hypothesized Mechanics for Selected Terms
These will be the design terms for modeling in the lower-temperature regime. We exclude ironing, as it did not exhibit significant or large effect (effect estimate magnitude less than 1 lb for both models). While its impact does increase with decreasing temperature, it remains very small at 240 C. Thus, we conclude that it's not worth the time and complexity ironing adds.

The 2FI terms left here are explained by the same plausible mechanism: temperature controls the viscocity of the extrudate and therefore the time-scaling across the other main effects.

Curvature terms are explained by distinct mechanisms. Flow is saturating; as we increase flow we eventually reach a point where the mesh pores are already full of plastic and additional flow doesn't increase strength. Speed seems to have a quadratic relationship over the domain we tested that is robust against changes in other parameters. This is likely caused by a balancing between lower speed allowing more time for plastic to ooze into the pores of the mesh, but also allowing more time for the mesh itself to weaken from nozzle heat. Temperature curvature is likely caused by a similar balancing mechanism to speed curvature. Increasing the temperature both allows the extrudate to better penetrate the mesh and accelerates the weakening of the mesh. In our low temperature testing, we expect to be squarely on the positive effect side of this curve (in the plastic-fracture domain). However, we still want to include temp^2 as a design term because it was highly significan in our previous model.

### Selecting Design Bounds
**Temperature: 200 C - 240 C**
Looking at the [high temperature adhesion study](#adhesion-strength-optimization-study), even when we include curvature in temperature, the optimal temperature setpoint is identified as 240 C (the lower bound for temperature). We want to be in the domain where increasing temperature increases strength, the same domain [previous studies](https://www.researchgate.net/figure/Dependence-of-the-adhesion-force-on-the-nozzle-temperature_fig2_321228371) have operated in. Thus, we select 240 C as our temperature upper bound.

Looking to our [factor level characterization](#experimental-notes-1), we see than prints were still able to adhere at 200 C, but failed at 190 C, so we select 200 C as our temperature lower bound. This lower temperature is in line with [previous studies](https://www.researchgate.net/figure/Dependence-of-the-adhesion-force-on-the-nozzle-temperature_fig2_321228371) using the same PLA on polyester as us.

**Flow: 150% - 250%**
Our previous testing showed that increased flow was beneficial to adhesion strength, with increasing linear effect strength at lower temperatures. Given we are operating at lower temperatures in this study, we expect this effect to strengthen and therefore take longer to saturate. This informs an increase of the upper bound from 200% to 250%.

**Z offset 0.2 mm - 0.3 mm**
Lower temperatures seem to make this effect more significant. We can't go below 0.2 mm though, as at that point the nozzle starts to deflect the mandrels during printing, which introduces mandrel flexibility as a process factor that could play a role in where the optimal set point lies. We want to avoid this complication, so we keep the lower bound at 0.2 mm.

**Speed 0.3 - 0.6**
Our prior study demonstrated speed curvature is not particularly sensitive to temperature, and the optimal speed multiplier we identified was very near the midpoint of the range of values tested. To get better resolution of this curvature, we shrink the range from 0.2 - 0.7 to 0.3 - 0.6.

**Ironing**
We aren't including ironing as a parameter, so it will be set to 0 for all runs.

### Study Sizing
**Finding Anticipated RMSE**
As discussed [previously](#statistical-analysis), residual variance in our previous model is not constant. There is a large jump in variance likely around the region where failure mode changes from plastic breaking to mesh breaking. We want to estimate the residual RMSE at low temperature - where we'll actually be testing in this study. Thus, we exclude all samples with temperature above 240 C from the previous data set and re-fit a second order RSM with speed, z offset, flow, and ironing with mandrel as a blocking term. This gave a model RMSE of **14.66014 lbs** (from summary of fit report); this isn't too far off of the center-point-estimated RMSE of [13.71069 lbs](#results) or the full-model RMSE of 12.73922 lbs.

**Building Model**
Sizing was similar as that for the [previous study](#methods-1), except we don't have to worry about factoring into account previously-collected center points.

In JMP's Custom Design tool,
1) Set optimality criterion to I-optimal.
2) Add response (adhesion strength) and factors.
3) Decide on the number of samples to try (should be divisible by 6 and 18 minimum for our set of parameters).
4) Add mandrel as a blocking factor with runs per block equal to the number of samples / 6.
5) Add all [selected model terms](#selecting-design-terms)
6) Set center points to 6 to give a good lack of fit estimate on curvature. Leave replicates as 0, JMP will add them optimally.
7) Make design, and under power analysis fill in the anticipated RSME (14.66014 lbs). We assume a minimum effect size of 10 lbs, as this is on the same order as the average mandrel effect from the mean and is roughly 10% of the average measured adhesion strength, which aligns with [NIST guidelines](https://www.itl.nist.gov/div898/handbook/pri/section5/pri5972.htm).
8) We want to achieve at least 0.8 statistical power - the interdisciplinary standard minimum according to the [literature](https://pmc.ncbi.nlm.nih.gov/articles/PMC7425741/). Repeat steps 3-7 until sufficient power has been achieved.

I chose to do 90 samples total, slightly above necessary accounting for the possibility of excluded samples (either from print failure or from mesh breaking modality). JMP populated this experiment with 8 replicates, with 6 center points this leaves 76 samples for estimation.

### Testing Methods
Same run construction and ADMET process as in [prior adhesion testing](#methods-1). All samples were imaged post-break and were categorized as either "plastic failure" or "mesh failure". Samples for which the mesh broke before the plastic interface will be discarded from analysis.

### Print Settings
Same as [factor level characterization](#print-settings)

### Printed Geometry
Same as [variance testing](#printed-geometry-1)

### Experimental Notes
See this [file](/Optimization%20Testing/Optimal%20Design%20Runs.xlsx).

### Initial Results
**Standard Least Squares (SLS) Model**
We start by building a standard least squares regression model with the same model terms used to build the runs. However, there is a clear megaphone shape in residuals by predicted value, implying that variance in adhesion strength increases as adhesion strength increases. Standard least squares models assume homoscedasticity, which this observation violates.

### Wider Variance Search
When building our runs, we relied on an assumption of homoscedasticity, and so placed many replicates around the center of the design space. Now knowing that variance changes with adhesion strength, it's important that we get estimate of the pure error across the entire workspace. Points were hand-chosen for this with the following logic:

1) Using the SLS model, predicted responses range from ~20 lbs to ~140 lbs, which I break up into 20 lb bins (20 to 40, 40 to 60, etc.) for a total of 6 bins.
2) From each bin, I select one point to replicate (true replicate, including mandrel)
3) When selecting points, I make sure across the 6 bins, all 6 mandrels are used (different mandrel for each bin) so as to increase testing efficiency
4) I try to select points with predicted value at the middle of each bin and I avoid points which are outside +/- 2 on externally studentized residuals from the SLS model to avoid using potentially outlying points.

It should be ok to use SLS to estimate predicted adhesion strength like this, as the model effects on mean predicted adhesion strength are relatively stable against heteroscedasticity.

I run these samples twice to get 2 repeats in a wider range across the design space (runs are reported in the [experimental notes](#experimental-notes-5)).

### Alternative Models
**Weighted Least Squares (WLS)**
Weighted least squares uses an estimate of the error variance to assign more weight to data points in which we have high confidence and less weight to data points in which we have low confidence. To set up WLS in JMP, I followed steps outlined in [Penn State's STAT462 material](https://online.stat.psu.edu/stat462/node/186/) for data who's residual vs fitted value plot resembles a megaphone:
1. Calculate predicted value and residuals from SLS analysis
2. Fit abs(residual) against predicted value to get estimates of $\sigma$.
3. Calculate weights as $1/\sigma^2$

Same model terms uses as in SLS, with addition of weights.

**Loglinear Variance (LLV)**
This is a model in JMP that simultaneously fits a model of the mean response and a model of the response variance. I assigned the same model terms to the mean model as were used in SLS, and included all main effects (including mandrel) in the model of variance.

### Model Comparison
See the [data file](/Optimization%20Testing/Figure%20Data%20and%20Model%20Comparison.xlsx) for details, results are summarized here.

All models (SLS, WLS, and LLV) predict very similar effects for modeled terms. Both heteroscedastic models (WLS and LLV) have good residual vs preicted behavior. WLS improved $R^2$ over SLS (0.86 vs 0.75) and had  better AICc than LLV (364.15 vs 898.56).

Both WLS and LLV predict that speed has almost no impact (through main effect or curvature) on adhesion strength. Similarly, both predict that strength is optimized at a maximum flow rate and a minimum z distance. Both predict similar maximum values (130.8 lbs for WLS vs 128.4 lbs for LLV).

The only substantive difference between WLS and LLV models is that WLS does not predict significant curvature in temperature ($p=0.056$ for WLS vs $p=0.0091$ for LLV). Consequently, WLS predicts maximizing temperature maximizes strength, while LLV wants a slightly cooler temperature (234.5 C vs 240 C). We intend to sweep temperature holding other parameters at their optimal setpoints; all other parameters are either insignificant or in agreement between models, so this discrepency can wait to be addressed through that new data.






