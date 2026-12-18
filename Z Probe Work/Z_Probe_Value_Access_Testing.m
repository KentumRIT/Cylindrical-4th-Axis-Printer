%% Finite sampling for more accurate time synchronization
% No live plotting, no pauses, no console output during acquisition.
% Measures HTTP request duration and intervals between changed readings.

clear;

% USER SETTINGS
duetIP = '192.168.2.14';    % Duet IP address
password = '';              % Machine password, if configured
scheme = 'http';            % Change to 'https' if configured
testDuration = 30;          % Acquisition duration (seconds)
maxSamples = 500000;        % Preallocated storage capacity

% HTTP CONFIGURATION

baseURL = [scheme '://' duetIP '/rr_model'];

options = weboptions( ...
    'Timeout', 5, ...
    'ContentType', 'json');

% Establish HTTP session if a machine password is configured.
if ~isempty(password)
    connection = webread( ...
        [baseURL '/rr_connect'], ...
        options, 'password', password);

    if connection.err ~= 0
        error('Could not connect to Duet. Check password.');
    end
end

% PREALLOCATE STORAGE

t = zeros(maxSamples,1);
requestTime = zeros(maxSamples,1);

X = zeros(maxSamples,1);
U = zeros(maxSamples,1);
probe = zeros(maxSamples,1);

n = 0;
errorMessage = '';

% ACQUISITION

timer = tic;

while toc(timer) < testDuration && n < maxSamples

    tStart = toc(timer);

    try

        % Single request for all required measurements
        response = webread( ...
            baseURL, ...
            options, ...
            'flags', 'fd4');

        tEnd = toc(timer);

        % Extract returned object model
        result = response.result;

        % Extract X and U user positions
        X_value = result.move.axes(1).machinePosition;
        U_value = result.move.axes(4).machinePosition;

        % Extract analog probe value
        probe_value = result.sensors.probes(1).value(1);

        % Store synchronized measurements
        n = n + 1;

        t(n) = (tStart + tEnd)/2;
        requestTime(n) = tEnd - tStart;

        X(n) = X_value;
        U(n) = U_value;
        probe(n) = probe_value;

    catch ME

        errorMessage = ME.message;
        break;

    end

end

totalElapsed = toc(timer);

% TRIM STORAGE

t = t(1:n);
requestTime = requestTime(1:n);

X = X(1:n);
U = U(1:n);
probe = probe(1:n);


% AQUISITION STATISTICS

fprintf('\n========== ACQUISITION RESULTS ==========\n');

fprintf('Total duration: %.3f s\n', totalElapsed);
fprintf('Total samples: %d\n', n);

fprintf('Average request duration: %.3f ms\n', ...
    mean(requestTime)*1000);

fprintf('Median request duration: %.3f ms\n', ...
    median(requestTime)*1000);

fprintf('Request throughput: %.2f Hz\n', ...
    n/totalElapsed);

fprintf('=========================================\n');

if ~isempty(errorMessage)
    fprintf('Acquisition error: %s\n', errorMessage);
end

%% Live analog probe monitor
% Continuously retrieves probe 0 through the RepRapFirmware HTTP API.

clear; close all;

% USER SETTINGS

duetIP = '192.168.2.14';    % Duet IP address
password = '';              % Machine password, if configured

pollPause = 0.001;          % Additional pause between requests (seconds)
maxSamples = 5000;          % Maximum points displayed

baseURL = ['http://' duetIP];

% HTTP CONFIGURATION

options = weboptions( ...
    'Timeout', 5, ...
    'ContentType', 'json');

% Establish HTTP session if a machine password is configured.
if ~isempty(password)
    connection = webread( ...
        [baseURL '/rr_connect'], ...
        options, 'password', password);

    if connection.err ~= 0
        error('Could not connect to Duet. Check password.');
    end
end

% INITIALIZE PLOT

fig = figure('Name', 'Duet Live Probe Monitor');

lineHandle = animatedline( ...
    'MaximumNumPoints', maxSamples, ...
    'LineWidth', 1.2);

xlabel('Elapsed Time (s)');
ylabel('Probe Reading');
title('Live Duet Probe Reading');

grid on;
hold on;

% DATA STORAGE

timestamps = [];
probeValues = [];
requestTimes = [];

t0 = tic;
iteration = 0;

fprintf('Starting live probe monitoring...\n');
fprintf('Close the figure to stop.\n\n');

% MAIN ACQUISITION LOOP

while isgraphics(fig)

    tRequest = tic;

    try
        % Retrieve live probe value through HTTP
        response = webread( ...
            [baseURL '/rr_model'], ...
            options, ...
            'key', 'sensors.probes[0].value', ...
            'flags', 'f');

        requestDuration = toc(tRequest);

        % Extract returned value
        rawValue = response.result;

        if iscell(rawValue)
            rawValue = rawValue{1};
        end

        if isstruct(rawValue) && isfield(rawValue, 'value')
            rawValue = rawValue.value;
        end

        if isempty(rawValue)
            warning('Empty probe reading received.');
            continue;
        end

        probeValue = double(rawValue(1));

        % Record sample
        elapsedTime = toc(t0);

        timestamps(end+1) = elapsedTime;
        probeValues(end+1) = probeValue;
        requestTimes(end+1) = requestDuration;

        iteration = iteration + 1;

        % Update plot
        addpoints(lineHandle, elapsedTime, probeValue);

        if mod(iteration, 10) == 0

            % Effective sampling rate
            if numel(timestamps) > 1
                dt = diff(timestamps);
                sampleRate = 1 / median(dt);
                avgRequestTime = mean(requestTimes);

                title(sprintf( ...
                    'Probe: %.3f | Rate: %.1f Hz | HTTP: %.1f ms', ...
                    probeValue, sampleRate, avgRequestTime*1000));
            end

        end

        drawnow limitrate;

    catch ME
        fprintf('HTTP acquisition error: %s\n', ME.message);
        break;
    end

    pause(pollPause);

end

% RESULTS

if numel(timestamps) > 1

    dt = diff(timestamps);

    fprintf('\n--- Acquisition Results ---\n');
    fprintf('Samples collected: %d\n', iteration);
    fprintf('Total duration: %.2f seconds\n', timestamps(end));
    fprintf('Average sampling rate: %.2f Hz\n', ...
        1/mean(dt));
    fprintf('Median sampling rate: %.2f Hz\n', ...
        1/median(dt));
    fprintf('Average HTTP request time: %.2f ms\n', ...
        mean(requestTimes)*1000);
    fprintf('Minimum HTTP request time: %.2f ms\n', ...
        min(requestTimes)*1000);

end