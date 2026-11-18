% Read CSV file
data = readtable('force_max.csv');

% Identify unique runs
runs = unique(data.Run);

% Generate distinct colors for each run
colors = lines(length(runs));

% Create figure
figure;
hold on;

% Plot each run
for i = 1:length(runs)

    % Extract data for current run
    runData = data(data.Run == runs(i), :);

    % Sort by Mandrel
    runData = sortrows(runData, 'Mandrel');

    % Normalize residuals by subtracting run average
    normalizedResidual = runData.Residual ./ mean(runData.Residual);

    % Shift residuals so Mandrel = 1 is zero
    mandrel1Index = find(runData.Mandrel == 1, 1);

    if isempty(mandrel1Index)
        warning('Run %g does not contain Mandrel = 1. Skipping shift.', runs(i));
        shiftedResidual = normalizedResidual;
    else
        shiftedResidual = normalizedResidual - normalizedResidual(mandrel1Index);
    end

    % Plot Residual vs. Mandrel
    plot(runData.Mandrel, shiftedResidual, 'o-', ...
        'Color', colors(i,:), ...
        'LineWidth', 1.2, ...
        'MarkerSize', 5);

end

% Format plot
xlabel('Mandrel');
ylabel('Normalized and Shifted Residual');
title('Run order Analysis');
yline(0, '--k', 'LineWidth', 1);
grid on;
box on;

% Set integer X-axis tick marks
xticks(floor(min(data.Mandrel)):ceil(max(data.Mandrel)));

hold off;