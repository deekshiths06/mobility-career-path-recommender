import { useState } from 'react';
import Icon from './Icon';
import { asText, optionsForField } from '../utils/profileSchema';

export function FieldShell({ id, label, error, required, help, children }) {
  const describedBy = error ? `${id}-error` : help ? `${id}-help` : undefined;
  return (
    <div className={`field${error ? ' field-invalid' : ''}`}>
      <label htmlFor={id}>
        {label}
        {required && <span className="required" aria-hidden="true"> *</span>}
      </label>
      {children(describedBy)}
      {help && !error && <p className="field-hint" id={`${id}-help`}>{help}</p>}
      {error && <p className="field-error" id={`${id}-error`} role="alert">{error}</p>}
    </div>
  );
}

export function TextField({
  id,
  label,
  value,
  onChange,
  error,
  required,
  type = 'text',
  min,
  max,
  step,
  placeholder,
  help,
  disabled,
  autoComplete,
}) {
  return (
    <FieldShell id={id} label={label} error={error} required={required} help={help}>
      {(describedBy) => (
        <input
          id={id}
          name={id}
          type={type}
          value={value}
          onChange={(event) => onChange(id, event.target.value)}
          aria-invalid={Boolean(error)}
          aria-describedby={describedBy}
          min={min}
          max={max}
          step={step}
          placeholder={placeholder}
          required={required}
          disabled={disabled}
          autoComplete={autoComplete}
        />
      )}
    </FieldShell>
  );
}

export function SelectField({ id, label, value, options, onChange, error, required, help, disabled, placeholder = 'Select an option' }) {
  const safeOptions = Array.isArray(options) ? options : [];
  return (
    <FieldShell id={id} label={label} error={error} required={required} help={help}>
      {(describedBy) => (
        <select
          id={id}
          name={id}
          value={value}
          onChange={(event) => onChange(id, event.target.value)}
          aria-invalid={Boolean(error)}
          aria-describedby={describedBy}
          disabled={disabled}
          required={required}
        >
          <option value="">{placeholder}</option>
          {safeOptions.map((option) => <option key={option} value={option}>{option}</option>)}
        </select>
      )}
    </FieldShell>
  );
}

export function ComboboxField({
  id,
  label,
  value,
  options,
  onChange,
  error,
  required,
  help,
  disabled,
  customKey,
  customValue,
  customLabel,
  customError,
}) {
  const showCustom = customKey && value === 'Other / Not listed';
  const safeOptions = Array.isArray(options) ? options : [];
  return (
    <div className="combobox-wrap">
      <FieldShell id={id} label={label} error={error} required={required} help={help}>
        {(describedBy) => (
          <div className="combobox-input">
            <Icon name="search" size={16} />
            <input
              id={id}
              name={id}
              type="text"
              list={`${id}-options`}
              value={value}
              onChange={(event) => onChange(id, event.target.value)}
              aria-invalid={Boolean(error)}
              aria-describedby={describedBy}
              disabled={disabled}
              required={required}
              autoComplete="off"
            />
            <datalist id={`${id}-options`}>
              {safeOptions.map((option) => <option key={option} value={option} />)}
            </datalist>
          </div>
        )}
      </FieldShell>
      {showCustom && (
        <TextField
          id={customKey}
          label={customLabel || `Describe ${label.toLowerCase()}`}
          value={customValue}
          onChange={onChange}
          error={customError}
          required
        />
      )}
    </div>
  );
}

export function MultiCombobox({ id, label, options, values, max, onChange, error, help }) {
  const [draft, setDraft] = useState('');
  const safeOptions = Array.isArray(options) ? options : [];
  const safeValues = Array.isArray(values) ? values : [];
  const atLimit = safeValues.length >= max;

  const addValue = () => {
    const value = asText(draft);
    if (!value || atLimit || safeValues.includes(value)) return;
    onChange(id, [...safeValues, value]);
    setDraft('');
  };

  const removeValue = (value) => {
    onChange(id, safeValues.filter((item) => item !== value));
  };

  return (
    <fieldset className={`field multi-field${error ? ' field-invalid' : ''}`}>
      <legend>
        {label}
        <span className="field-count">{safeValues.length}/{max}</span>
      </legend>
      {help && !error && <p className="field-hint">{help}</p>}
      <div className="combo-control">
        <div className="combobox-input">
          <Icon name="search" size={16} />
          <input
            id={`${id}-draft`}
            type="text"
            list={`${id}-options`}
            value={draft}
            onChange={(event) => setDraft(event.target.value)}
            onKeyDown={(event) => {
              if (event.key === 'Enter') {
                event.preventDefault();
                addValue();
              }
            }}
            placeholder={atLimit ? 'Maximum reached' : 'Type or choose an option'}
            disabled={atLimit}
            aria-describedby={error ? `${id}-error` : undefined}
          />
          <datalist id={`${id}-options`}>
            {safeOptions.map((option) => <option key={option} value={option} />)}
          </datalist>
        </div>
        <button type="button" className="btn btn-secondary btn-small" onClick={addValue} disabled={atLimit || !draft.trim()}>
          Add
        </button>
      </div>
      {safeValues.length > 0 && (
        <ul className="chip-list">
          {safeValues.map((value) => (
            <li className="chip removable" key={value}>
              <span>{value}</span>
              <button type="button" onClick={() => removeValue(value)} aria-label={`Remove ${value}`}>
                <Icon name="x-circle" size={14} />
              </button>
            </li>
          ))}
        </ul>
      )}
      {error && <p className="field-error" id={`${id}-error`} role="alert">{error}</p>}
    </fieldset>
  );
}

export function RadioGroup({ name, label, value, onChange, error, required }) {
  const options = [
    { label: 'Yes', value: true },
    { label: 'No', value: false },
  ];
  return (
    <fieldset className={`field${error ? ' field-invalid' : ''}`}>
      <legend>
        {label}
        {required && <span className="required" aria-hidden="true"> *</span>}
      </legend>
      <div className="option-grid">
        {options.map((option) => {
          const checked = value === option.value;
          return (
            <label key={option.label} className={`option-chip${checked ? ' selected' : ''}`}>
              <input
                type="radio"
                name={name}
                value={String(option.value)}
                checked={checked}
                onChange={() => onChange(name, option.value)}
              />
              <span>{option.label}</span>
            </label>
          );
        })}
      </div>
      {error && <p className="field-error" role="alert">{error}</p>}
    </fieldset>
  );
}

export function LocationGroup({ prefix, title, values, options, errors, onChange, loading, metadata }) {
  const stateValue = asText(values[`${prefix}state`]);
  const districtValue = asText(values[`${prefix}district`]);
  const levels = [
    { key: 'country', label: 'Country', options: [asText(values.country) || 'India'], disabled: true, help: '' },
    { key: 'state', label: 'State / union territory', options: options.states, disabled: false, help: 'Choose a state/UT or type your own.' },
    { key: 'district', label: 'District', options: options.districts, disabled: false, help: stateValue && options.districts.length === 0 && !loading ? 'No district list for this selection. You can type the district name.' : (stateValue ? 'Choose a district or type your own.' : 'Select a state first, or type a district.') },
    { key: 'city', label: 'City / town', options: options.cities, disabled: false, help: districtValue && options.cities.length === 0 && !loading ? 'No city list for this district. Type the city/town name.' : (districtValue ? 'Choose a city/town or type your own.' : 'Select a district first, or type a city/town.') },
  ];

  return (
    <fieldset className="field location-group">
      <legend>{title}</legend>
      <div className="form-grid">
        {levels.map((level) => {
          const name = level.key === 'country' ? 'country' : `${prefix}${level.key}`;
          const customKey = `${name}_custom`;
          return (
            <ComboboxField
              key={`${prefix}${level.key}`}
              id={name}
              label={level.label}
              value={level.key === 'country' ? asText(values.country) || 'India' : values[name]}
              options={level.options}
              onChange={onChange}
              error={errors[name]}
              disabled={level.disabled}
              help={level.help}
              customKey={customKey}
              customValue={values[customKey]}
              customError={errors[customKey]}
            />
          );
        })}
      </div>
      {loading && <p className="field-hint">Loading location suggestions...</p>}
      <p className="field-hint">If your exact location is not listed, type it manually. Manual entries are saved with your profile.</p>
      {metadata?.source && (
        <p className="field-hint location-source-note">
          Source: {metadata.source}{metadata.snapshot_date && ` (snapshot ${metadata.snapshot_date})`}
        </p>
      )}
    </fieldset>
  );
}

export function BudgetFields({ budget, options, errors, onChange }) {
  const band = asText(budget.band);
  const bind = (name) => (id, value) => onChange(name, value);
  return (
    <fieldset className="field budget-fields">
      <legend>How much are you interested in spending on learning and career development?</legend>
      <div className="form-grid">
        <SelectField
          id="budget_band"
          label="Budget amount / range"
          value={budget.band}
          options={options.budgetBands}
          onChange={bind('band')}
          error={errors.budget_band}
          required
        />
        {band === 'Custom budget' && (
          <TextField
            id="budget_custom_amount"
            label="Custom amount (INR)"
            type="number"
            min="0"
            step="0.01"
            value={budget.custom_amount}
            onChange={bind('custom_amount')}
            error={errors.budget_custom_amount}
            required
          />
        )}
        <SelectField
          id="budget_period"
          label="Budget period"
          value={budget.period}
          options={options.budgetPeriods}
          onChange={bind('period')}
          error={errors.budget_period}
        />
        <SelectField
          id="budget_preferred_duration"
          label="Preferred learning duration"
          value={budget.preferred_duration}
          options={options.learningDurations || []}
          onChange={bind('preferred_duration')}
          error={errors.budget_preferred_duration}
        />
        <SelectField
          id="budget_course_preference"
          label="Course preference"
          value={budget.course_preference}
          options={options.coursePreferences}
          onChange={bind('course_preference')}
        />
        <SelectField
          id="budget_mode"
          label="Preferred mode"
          value={budget.mode}
          options={options.learningModes}
          onChange={bind('mode')}
        />
      </div>
    </fieldset>
  );
}

export function FieldGroup({ title, description, children }) {
  return (
    <div className="field-group">
      <div className="field-group-head">
        <h3>{title}</h3>
        {description && <p>{description}</p>}
      </div>
      <div className="form-grid">{children}</div>
    </div>
  );
}

export function ReviewList({ items }) {
  return (
    <dl className="review-list">
      {items.map((item) => (
        <div key={item.label} className="review-row">
          <dt>{item.label}</dt>
          <dd>{item.value || 'Not provided'}</dd>
        </div>
      ))}
    </dl>
  );
}

export function ListField(props) {
  return (
    <MultiCombobox
      id={props.name}
      label={props.label}
      options={optionsForField(props.options, props.name, props.form)}
      values={props.form[props.name]}
      max={props.max}
      onChange={props.onChange}
      error={props.errors[props.name]}
      help={props.help}
    />
  );
}
