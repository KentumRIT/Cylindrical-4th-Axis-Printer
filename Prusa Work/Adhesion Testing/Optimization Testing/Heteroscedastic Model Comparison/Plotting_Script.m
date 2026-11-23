
%% Compare SLS, WLS, LNT, and LLV statistical models
% Main effects: 1x4 subplot
% Two-factor interactions: 5x5 subplot
%
% Factor values are coded from -1 (low) to +1 (high).
% All factors not explicitly varied are held at their center points.
%
% Interaction plots:
%   X-axis = column factor
%   Solid lines = row factor held at high (+1)
%   Dashed lines = row factor held at low (-1)
%   Colors = statistical models
%
% The fifth row and column of the 5x5 interaction figure are left blank
% because the CSV contains four independent factors.

clear; clc; close all;

%% 1. Import data

filename = 'Model Terms.csv';
T = readtable(filename, 'VariableNamingRule', 'preserve');

termNames = string(T.Term);

models = {'SLS','WLS','LNT','LLV'};
nModels = numel(models);

% Extract factor names and their physical ranges from linear terms
linearIdx = ~contains(termNames, "*") & ...
            termNames ~= "Intercept";

factorNames = strings(sum(linearIdx),1);
factorLow = zeros(sum(linearIdx),1);
factorHigh = zeros(sum(linearIdx),1);

j = 0;

for i = 1:height(T)
    if linearIdx(i)
        j = j + 1;

        tokens = regexp(char(termNames(i)), ...
            '^(.*)\(([-+0-9.eE]+),([-+0-9.eE]+)\)$', ...
            'tokens', 'once');

        if isempty(tokens)
            error('Could not parse factor range: %s', termNames(i));
        end

        factorNames(j) = string(tokens{1});
        factorLow(j) = str2double(tokens{2});
        factorHigh(j) = str2double(tokens{3});
    end
end

nFactors = numel(factorNames);

if nFactors ~= 4
    error('Expected four factors, but found %d.', nFactors);
end

% Convert model coefficients to a matrix
B = zeros(height(T), nModels);

for m = 1:nModels
    B(:,m) = T.(models{m});
end

% Distinct colors for each statistical model
modelColors = lines(nModels);

%% 2. Identify available interaction terms

interactionExists = false(nFactors,nFactors);

for r = 1:nFactors
    for c = 1:nFactors

        if r == c
            continue;
        end

        interactionName = sort([factorNames(r), factorNames(c)]);
        interactionName = strjoin(interactionName, "*");

        interactionExists(r,c) = any(termNames == interactionName);

    end
end


%% 3. Main effects (1x4, shared Y-axis)

figure('Name','Main Effects','Color','w', ...
    'Position',[100 150 1500 450]);

xPlot = linspace(-1,1,101);

% Store predictions so we can calculate a common Y-axis range
mainEffects = zeros(numel(xPlot), nModels, nFactors);

for f = 1:nFactors
    for m = 1:nModels
        for k = 1:numel(xPlot)

            x = zeros(nFactors,1);
            x(f) = xPlot(k);

            mainEffects(k,m,f) = predictModel( ...
                x, termNames, B(:,m), factorNames);

            if models(m) == "LNT"
                mainEffects(k,m,f) = exp(mainEffects(k,m,f));
            end

        end
    end
end

% Determine common Y-axis limits across all four plots
yMin = min(mainEffects(:));
yMax = max(mainEffects(:));

yPadding = 0.05 * (yMax-yMin);

if yPadding == 0
    yPadding = 1;
end

commonYLim = [yMin-yPadding, yMax+yPadding];

% Create 1x4 subplot layout
tiledlayout(1,4,'TileSpacing','compact','Padding','compact');

for f = 1:nFactors

    nexttile;
    hold on;
    grid on;
    box on;

    for m = 1:nModels

        plot(linspace(factorLow(f),factorHigh(f),101), ...
            mainEffects(:,m,f), ...
            'LineWidth',2, ...
            'Color',modelColors(m,:));

    end

    xlabel(factorNames(f),'Interpreter','none');
    title(factorNames(f),'Interpreter','none');

    ylim(commonYLim);

    if f == 1
        ylabel('Predicted response');
        legend(models,'Location','best');
    end

end

sgtitle('Main Effects: Comparison of Statistical Models');


%% 4. Two-factor interactions (5x5)

figure('Name','Two-Factor Interactions','Color','w', ...
       'Position',[50 50 1500 1100]);

for r = 1:5
    for c = 1:5

        subplot(5,5,(r-1)*5+c);

        % Fifth row and column are intentionally unused
        if r > nFactors || c > nFactors
            axis off;
            continue;
        end

        % Diagonal: identify the corresponding factor
        if r == c
            axis off;

            text(0.5,0.5, ...
                sprintf('%s',factorNames(r)), ...
                'HorizontalAlignment','center', ...
                'VerticalAlignment','middle', ...
                'FontSize',12, ...
                'FontWeight','bold', ...
                'Interpreter','none');

            continue;
        end

        % Only plot pairs with an existing 2FI term
        if ~interactionExists(r,c)
            axis off;
            continue;
        end

        hold on;
        grid on;
        box on;

        xPlot = linspace(-1,1,101);

        xPhysical = factorLow(c) + ...
            (xPlot+1)/2 .* (factorHigh(c)-factorLow(c));

        % Plot each model at high and low settings of row factor
        for m = 1:nModels

            for setting = [-1, 1]

                y = zeros(size(xPlot));

                for k = 1:numel(xPlot)

                    x = zeros(nFactors,1);

                    % Column factor varies across its range
                    x(c) = xPlot(k);

                    % Row factor held at low or high
                    x(r) = setting;

                    % All remaining factors held at their center
                    y(k) = predictModel(x, termNames, ...
                                        B(:,m), factorNames);
                    
                    if models(m) == "LNT"
                        y(k) = exp(y(k));
                    end
                end

                % Solid = high; dashed = low
                if setting == 1
                    lineStyle = '-';
                else
                    lineStyle = '--';
                end

                plot(xPhysical,y, ...
                    'Color',modelColors(m,:), ...
                    'LineStyle',lineStyle, ...
                    'LineWidth',1.5);

            end
        end

        xlabel(factorNames(c),'Interpreter','none','FontSize',8);
        ylabel('Predicted response','FontSize',8);

        title(sprintf('%s vs. %s', ...
            factorNames(r),factorNames(c)), ...
            'Interpreter','none','FontSize',9);

        % Label axes with physical factor ranges
        xlim([factorLow(c),factorHigh(c)]);

    end
end

sgtitle({'Two-Factor Interactions: Comparison of Statistical Models', ...
    'Color = Model | Solid = Row Factor High | Dashed = Row Factor Low'});

% Shared model color key
hold on;
legendHandles = gobjects(nModels,1);

for m = 1:nModels
    legendHandles(m) = plot(nan,nan, ...
        'Color',modelColors(m,:), ...
        'LineWidth',2);
end

legend(legendHandles,models,'Orientation','horizontal', ...
    'Location','southoutside');

%% 5. Prediction function

function y = predictModel(x, termNames, coefficients, factorNames)

    % Evaluate the complete polynomial model at coded factor values.
    % x contains one coded value per factor (-1 to +1).

    y = 0;

    for i = 1:numel(termNames)

        term = char(termNames(i));
        coefficient = coefficients(i);

        if strcmp(term,'Intercept')
            y = y + coefficient;
            continue;
        end

        % Split interaction and quadratic terms
        if contains(term,'*')
            parts = split(string(term),'*');
        else
            % Remove the physical range notation from linear terms
            parts = string(regexprep(term,'\([-+0-9.eE]+,[-+0-9.eE]+\)$',''));
        end

        termValue = 1;

        for p = 1:numel(parts)

            factorIndex = find(factorNames == strtrim(parts(p)),1);

            if isempty(factorIndex)
                error('Unrecognized factor in model term: %s',term);
            end

            termValue = termValue * x(factorIndex);

        end

        y = y + coefficient * termValue;

    end
end
