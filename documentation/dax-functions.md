# DAX Function Reference

> Compiled from Microsoft Learn: https://learn.microsoft.com/en-us/dax/dax-function-reference

---

## Table of Contents

1. [Aggregation Functions](#aggregation-functions)
2. [Date and Time Functions](#date-and-time-functions)
3. [Time Intelligence Functions](#time-intelligence-functions)
4. [Filter Functions](#filter-functions)
5. [Information Functions](#information-functions)
6. [Logical Functions](#logical-functions)
7. [Math and Trigonometry Functions](#math-and-trigonometry-functions)
8. [Statistical Functions](#statistical-functions)
9. [Table Manipulation Functions](#table-manipulation-functions)
10. [Text Functions](#text-functions)
11. [Relationship Functions](#relationship-functions)
12. [Financial Functions](#financial-functions)

---

## Aggregation Functions

Functions that calculate scalar values such as count, sum, average, minimum, or maximum for all rows in a column or table as defined by the expression.

| Function | Syntax | Description |
|----------|--------|-------------|
| APPROXIMATEDISTINCTCOUNT | `APPROXIMATEDISTINCTCOUNT(<columnName>)` | Returns an estimated count of unique values in a column. |
| AVERAGE | `AVERAGE(<column>)` | Returns the average (arithmetic mean) of all the numbers in a column. |
| AVERAGEA | `AVERAGEA(<column>)` | Returns the average of the values in a column, handling non-numeric values. |
| AVERAGEX | `AVERAGEX(<table>, <expression>)` | Calculates the average of expressions evaluated over a table. |
| COUNT | `COUNT(<column>)` | Counts rows with non-blank values. Does not support Boolean. |
| COUNTA | `COUNTA(<column>)` | Counts rows with non-blank values. Supports Boolean. |
| COUNTAX | `COUNTAX(<table>, <expression>)` | Counts non-blank results of an expression over a table. |
| COUNTBLANK | `COUNTBLANK(<column>)` | Counts the number of blank cells in a column. |
| COUNTROWS | `COUNTROWS([<table>])` | Counts the number of rows in a table or table expression. |
| COUNTX | `COUNTX(<table>, <expression>)` | Counts rows with a numeric expression result. |
| DISTINCTCOUNT | `DISTINCTCOUNT(<column>)` | Counts the number of distinct values in a column. |
| DISTINCTCOUNTNOBLANK | `DISTINCTCOUNTNOBLANK(<column>)` | Counts distinct values in a column, excluding blanks. |
| MAX | `MAX(<column>)` or `MAX(<expr1>, <expr2>)` | Returns the largest numeric value. |
| MAXA | `MAXA(<column>)` | Returns the largest value including logical and text. |
| MAXX | `MAXX(<table>, <expression>)` | Returns the largest value from an expression per row. |
| MIN | `MIN(<column>)` or `MIN(<expr1>, <expr2>)` | Returns the smallest numeric value. |
| MINA | `MINA(<column>)` | Returns the smallest value including logical and text. |
| MINX | `MINX(<table>, <expression>)` | Returns the smallest value from an expression per row. |
| PRODUCT | `PRODUCT(<column>)` | Returns the product of numbers in a column. |
| PRODUCTX | `PRODUCTX(<table>, <expression>)` | Returns the product of an expression per row. |
| SUM | `SUM(<column>)` | Adds all the numbers in a column. |
| SUMX | `SUMX(<table>, <expression>)` | Returns the sum of an expression per row. |

---

## Date and Time Functions

Functions for working with dates and times, based on the datetime data type.

| Function | Syntax | Description |
|----------|--------|-------------|
| CALENDAR | `CALENDAR(<start_date>, <end_date>)` | Returns a table with a "Date" column of contiguous dates. |
| CALENDARAUTO | `CALENDARAUTO([<fiscal_year_end_month>])` | Returns an auto-calculated contiguous date table. |
| DATE | `DATE(<year>, <month>, <day>)` | Returns the specified date in datetime format. |
| DATEDIFF | `DATEDIFF(<start_date>, <end_date>, <interval>)` | Returns interval boundaries between two dates. |
| DATEVALUE | `DATEVALUE(<date_text>)` | Converts text to datetime. |
| DAY | `DAY(<date>)` | Returns the day of the month (1-31). |
| EDATE | `EDATE(<start_date>, <months>)` | Returns a date offset by months. |
| EOMONTH | `EOMONTH(<start_date>, <months>)` | Returns last day of the month, offset by months. |
| HOUR | `HOUR(<datetime>)` | Returns the hour (0-23). |
| MINUTE | `MINUTE(<datetime>)` | Returns the minute (0-59). |
| MONTH | `MONTH(<datetime>)` | Returns the month (1-12). |
| NETWORKDAYS | `NETWORKDAYS(<start_date>, <end_date>[, <holidays>])` | Returns whole workdays between two dates. |
| NOW | `NOW()` | Returns the current date and time. |
| QUARTER | `QUARTER(<datetime>)` | Returns the quarter (1-4). |
| SECOND | `SECOND(<time>)` | Returns the seconds (0-59). |
| TIME | `TIME(<hour>, <minute>, <second>)` | Converts h/m/s to datetime. |
| TIMEVALUE | `TIMEVALUE(<time_text>)` | Converts time text to datetime. |
| TODAY | `TODAY()` | Returns the current date. |
| UTCNOW | `UTCNOW()` | Returns the current UTC date and time. |
| UTCTODAY | `UTCTODAY()` | Returns the current UTC date. |
| WEEKDAY | `WEEKDAY(<date>[, <return_type>])` | Returns day of week (1-7). |
| WEEKNUM | `WEEKNUM(<date>[, <return_type>])` | Returns the week number. |
| YEAR | `YEAR(<date>)` | Returns the year (1900-9999). |
| YEARFRAC | `YEARFRAC(<start_date>, <end_date>[, <basis>])` | Returns fraction of year between two dates. |

---

## Time Intelligence Functions

Functions for time-period comparisons using built-in calendar knowledge.

### Date Navigation

| Function | Syntax | Description |
|----------|--------|-------------|
| FIRSTDATE | `FIRSTDATE(<dates>)` | First date in the current context. |
| LASTDATE | `LASTDATE(<dates>)` | Last date in the current context. |
| DATEADD | `DATEADD(<dates>, <number>, <interval>)` | Dates shifted by specified intervals. |
| DATESBETWEEN | `DATESBETWEEN(<dates>, <start>, <end>)` | Dates from start to end. |
| DATESINPERIOD | `DATESINPERIOD(<dates>, <start>, <number>, <interval>)` | Dates for a specified period. |
| PARALLELPERIOD | `PARALLELPERIOD(<dates>, <number>, <interval>)` | Parallel period shifted in time. |
| SAMEPERIODLASTYEAR | `SAMEPERIODLASTYEAR(<dates>)` | Same period one year back. |

### Start/End of Period

| Function | Syntax | Description |
|----------|--------|-------------|
| STARTOFWEEK | `STARTOFWEEK(<dates>)` | First date of the week. |
| STARTOFMONTH | `STARTOFMONTH(<dates>)` | First date of the month. |
| STARTOFQUARTER | `STARTOFQUARTER(<dates>)` | First date of the quarter. |
| STARTOFYEAR | `STARTOFYEAR(<dates>[, <year_end_date>])` | First date of the year. |
| ENDOFWEEK | `ENDOFWEEK(<dates>)` | Last date of the week. |
| ENDOFMONTH | `ENDOFMONTH(<dates>)` | Last date of the month. |
| ENDOFQUARTER | `ENDOFQUARTER(<dates>)` | Last date of the quarter. |
| ENDOFYEAR | `ENDOFYEAR(<dates>[, <year_end_date>])` | Last date of the year. |

### Previous/Next Period

| Function | Syntax | Description |
|----------|--------|-------------|
| PREVIOUSDAY | `PREVIOUSDAY(<dates>)` | All dates from the previous day. |
| PREVIOUSWEEK | `PREVIOUSWEEK(<dates>)` | All dates from the previous week. |
| PREVIOUSMONTH | `PREVIOUSMONTH(<dates>)` | All dates from the previous month. |
| PREVIOUSQUARTER | `PREVIOUSQUARTER(<dates>)` | All dates from the previous quarter. |
| PREVIOUSYEAR | `PREVIOUSYEAR(<dates>[, <year_end_date>])` | All dates from the previous year. |
| NEXTDAY | `NEXTDAY(<dates>)` | All dates from the next day. |
| NEXTWEEK | `NEXTWEEK(<dates>)` | All dates from the next week. |
| NEXTMONTH | `NEXTMONTH(<dates>)` | All dates from the next month. |
| NEXTQUARTER | `NEXTQUARTER(<dates>)` | All dates in the next quarter. |
| NEXTYEAR | `NEXTYEAR(<dates>[, <year_end_date>])` | All dates in the next year. |

### Period-to-Date

| Function | Syntax | Description |
|----------|--------|-------------|
| DATESWTD | `DATESWTD(<dates>)` | Dates for week to date. |
| DATESMTD | `DATESMTD(<dates>)` | Dates for month to date. |
| DATESQTD | `DATESQTD(<dates>)` | Dates for quarter to date. |
| DATESYTD | `DATESYTD(<dates>[, <year_end_date>])` | Dates for year to date. |
| TOTALWTD | `TOTALWTD(<expression>, <dates>[, <filter>])` | Expression value for week to date. |
| TOTALMTD | `TOTALMTD(<expression>, <dates>[, <filter>])` | Expression value for month to date. |
| TOTALQTD | `TOTALQTD(<expression>, <dates>[, <filter>])` | Expression value for quarter to date. |
| TOTALYTD | `TOTALYTD(<expression>, <dates>[, <filter>][, <year_end>])` | Expression value for year to date. |

### Opening/Closing Balance

| Function | Syntax | Description |
|----------|--------|-------------|
| OPENINGBALANCEWEEK | `OPENINGBALANCEWEEK(<expression>, <dates>[, <filter>])` | Value at first date of week. |
| OPENINGBALANCEMONTH | `OPENINGBALANCEMONTH(<expression>, <dates>[, <filter>])` | Value at first date of month. |
| OPENINGBALANCEQUARTER | `OPENINGBALANCEQUARTER(<expression>, <dates>[, <filter>])` | Value at first date of quarter. |
| OPENINGBALANCEYEAR | `OPENINGBALANCEYEAR(<expression>, <dates>[, <filter>][, <year_end>])` | Value at first date of year. |
| CLOSINGBALANCEWEEK | `CLOSINGBALANCEWEEK(<expression>, <dates>[, <filter>])` | Value at last date of week. |
| CLOSINGBALANCEMONTH | `CLOSINGBALANCEMONTH(<expression>, <dates>[, <filter>])` | Value at last date of month. |
| CLOSINGBALANCEQUARTER | `CLOSINGBALANCEQUARTER(<expression>, <dates>[, <filter>])` | Value at last date of quarter. |
| CLOSINGBALANCEYEAR | `CLOSINGBALANCEYEAR(<expression>, <dates>[, <filter>][, <year_end>])` | Value at last date of year. |

---

## Filter Functions

Functions for filtering, lookup, and data context manipulation.

### Core Filter Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| ALL | `ALL(<table_or_column>[, <col>...])` | All rows/values ignoring filters. |
| ALLCROSSFILTERED | `ALLCROSSFILTERED(<table>)` | Clears all filters on a table. |
| ALLEXCEPT | `ALLEXCEPT(<table>, <col>[, <col>...])` | Removes filters except on specified columns. |
| ALLNOBLANKROW | `ALLNOBLANKROW(<table_or_column>)` | All rows except blank, ignoring filters. |
| ALLSELECTED | `ALLSELECTED([<table_or_column>[, <col>...]])` | Removes context filters, retains query filters. |
| CALCULATE | `CALCULATE(<expression>[, <filter>...])` | Evaluates expression in modified filter context. |
| CALCULATETABLE | `CALCULATETABLE(<expression>[, <filter>...])` | Evaluates table expression in modified filter context. |
| FILTER | `FILTER(<table>, <filter>)` | Returns a filtered subset of a table. |
| KEEPFILTERS | `KEEPFILTERS(<expression>)` | Modifies filter application in CALCULATE. |
| REMOVEFILTERS | `REMOVEFILTERS([<table_or_column>[, <col>...]])` | Clears specified filters. |
| SELECTEDVALUE | `SELECTEDVALUE(<column>[, <alternate>])` | Value when filtered to one distinct value. |

### Lookup Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| EARLIER | `EARLIER(<column>[, <number>])` | Current value in outer evaluation pass. |
| EARLIEST | `EARLIEST(<column>)` | Current value in outermost evaluation pass. |
| LOOKUPVALUE | `LOOKUPVALUE(<result_col>, <search_col>, <search_val>[, ...])` | Returns matching row value. |

### Window Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| INDEX | `INDEX(<position>[, <relation>][, <orderBy>][, <blanks>][, <partitionBy>][, <matchBy>])` | Row at absolute position in partition. |
| OFFSET | `OFFSET(<delta>[, <relation>][, <orderBy>][, <blanks>][, <partitionBy>][, <matchBy>])` | Row offset from current row. |
| WINDOW | `WINDOW(<from>, <from_type>, <to>, <to_type>[, ...])` | Multiple rows in an interval. |
| RANK | `RANK([<ties>][, <relation>][, <orderBy>][, <blanks>][, <partitionBy>][, <matchBy>])` | Ranking within interval. |
| ROWNUMBER | `ROWNUMBER([<relation>][, <orderBy>][, <blanks>][, <partitionBy>][, <matchBy>])` | Unique row ranking. |
| ORDERBY | `ORDERBY(<columnName>[, <order>][, ...])` | Sort order within partitions. |
| PARTITIONBY | `PARTITIONBY(<columnName>[, ...])` | Partition columns for window functions. |
| MATCHBY | `MATCHBY(<columnName>[, ...])` | Columns to match and identify current row. |

### Visual Calculation Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| FIRST | `FIRST(<expression>[, <axis>][, <blanks>][, <reset>])` | Value from first row of axis. |
| LAST | `LAST(<expression>[, <axis>][, <blanks>][, <reset>])` | Value from last row of axis. |
| NEXT | `NEXT(<expression>[, <steps>][, <axis>][, <blanks>][, <reset>])` | Value from next row. |
| PREVIOUS | `PREVIOUS(<expression>[, <steps>][, <axis>][, <blanks>][, <reset>])` | Value from previous row. |
| RANGE | `RANGE(<distance>[, <axis>][, <blanks>][, <reset>])` | Interval of rows relative to current. |
| MOVINGAVERAGE | `MOVINGAVERAGE(<expression>, <windowSize>[, <axis>][, <blanks>][, <reset>])` | Moving average along axis. |
| RUNNINGSUM | `RUNNINGSUM(<expression>[, <axis>][, <blanks>][, <reset>])` | Running sum along axis. |
| LOOKUP | `LOOKUP(<value>, <lookupTable>[, <default>])` | Visual calc lookup. |
| LOOKUPWITHTOTALS | `LOOKUPWITHTOTALS(<value>, <lookupTable>[, <default>])` | Visual calc lookup without filter inference. |

---

## Information Functions

Functions that examine values and return type/state information.

### Type Checking

| Function | Syntax | Description |
|----------|--------|-------------|
| ISBLANK | `ISBLANK(<value>)` | TRUE if value is blank. |
| ISBOOLEAN / ISLOGICAL | `ISBOOLEAN(<value>)` | TRUE if value is logical. |
| ISCURRENCY / ISDECIMAL | `ISCURRENCY(<value>)` | TRUE if value is decimal. |
| ISDATETIME | `ISDATETIME(<value>)` | TRUE if value is date/time. |
| ISDOUBLE | `ISDOUBLE(<value>)` | TRUE if value is floating-point. |
| ISEMPTY | `ISEMPTY(<table_expression>)` | TRUE if table is empty. |
| ISERROR | `ISERROR(<value>)` | TRUE if value is an error. |
| ISEVEN | `ISEVEN(<number>)` | TRUE if number is even. |
| ISINT64 / ISINTEGER | `ISINTEGER(<value>)` | TRUE if value is whole number. |
| ISNONTEXT | `ISNONTEXT(<value>)` | TRUE if not text. |
| ISNUMBER / ISNUMERIC | `ISNUMBER(<value>)` | TRUE if value is a number. |
| ISODD | `ISODD(<number>)` | TRUE if number is odd. |
| ISTEXT / ISSTRING | `ISTEXT(<value>)` | TRUE if value is text. |

### Filter State

| Function | Syntax | Description |
|----------|--------|-------------|
| HASONEFILTER | `HASONEFILTER(<columnName>)` | TRUE when one direct filter on column. |
| HASONEVALUE | `HASONEVALUE(<columnName>)` | TRUE when filtered to one distinct value. |
| ISCROSSFILTERED | `ISCROSSFILTERED(<columnName>)` | TRUE when cross-filtered. |
| ISFILTERED | `ISFILTERED(<columnName>)` | TRUE when directly filtered. |
| ISINSCOPE | `ISINSCOPE(<columnName>)` | TRUE when column is hierarchy level. |

### Content and Metadata

| Function | Syntax | Description |
|----------|--------|-------------|
| COLUMNSTATISTICS | `COLUMNSTATISTICS()` | Table of statistics for all columns. |
| CONTAINS | `CONTAINS(<table>, <col>, <val>[, ...])` | TRUE if values exist in columns. |
| CONTAINSROW | `CONTAINSROW(<tableExpr>, <scalarExpr>[, ...])` | TRUE if row exists in table. |
| CONTAINSSTRING | `CONTAINSSTRING(<within>, <find>)` | TRUE if string contains another. |
| CONTAINSSTRINGEXACT | `CONTAINSSTRINGEXACT(<within>, <find>)` | TRUE if contains (case-sensitive). |
| CUSTOMDATA | `CUSTOMDATA()` | CustomData from connection string. |
| ISAFTER | `ISAFTER(<value>, <compareValue>[, <order>][, ...])` | TRUE for row meeting conditions. |
| ISONORAFTER | `ISONORAFTER(<value>, <compareValue>[, <order>][, ...])` | TRUE for row on or after position. |
| ISSUBTOTAL | `ISSUBTOTAL(<columnName>)` | TRUE for subtotal rows. |
| NONVISUAL | `NONVISUAL(<expression>)` | Marks filter as non-visual. |

### Calculation Items

| Function | Syntax | Description |
|----------|--------|-------------|
| ISSELECTEDMEASURE | `ISSELECTEDMEASURE(<measure>[, ...])` | TRUE if measure is in context. |
| SELECTEDMEASURE | `SELECTEDMEASURE()` | References contextual measure. |
| SELECTEDMEASUREFORMATSTRING | `SELECTEDMEASUREFORMATSTRING()` | Format string of contextual measure. |
| SELECTEDMEASURENAME | `SELECTEDMEASURENAME()` | Name of contextual measure. |

### User Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| USERCULTURE | `USERCULTURE()` | Current user locale. |
| USERNAME | `USERNAME()` | Domain and username. |
| USEROBJECTID | `USEROBJECTID()` | Current user Object ID/SID. |
| USERPRINCIPALNAME | `USERPRINCIPALNAME()` | User principal name. |

---

## Logical Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| AND | `AND(<logical1>, <logical2>)` | TRUE if both are TRUE. |
| BITAND | `BITAND(<number1>, <number2>)` | Bitwise AND. |
| BITLSHIFT | `BITLSHIFT(<number>, <shift_amount>)` | Bit shift left. |
| BITOR | `BITOR(<number1>, <number2>)` | Bitwise OR. |
| BITRSHIFT | `BITRSHIFT(<number>, <shift_amount>)` | Bit shift right. |
| BITXOR | `BITXOR(<number1>, <number2>)` | Bitwise XOR. |
| COALESCE | `COALESCE(<expr1>, <expr2>[, ...])` | First non-BLANK expression. |
| FALSE | `FALSE()` | Returns FALSE. |
| IF | `IF(<test>, <value_if_true>[, <value_if_false>])` | Conditional return. |
| IF.EAGER | `IF.EAGER(<test>, <value_if_true>[, <value_if_false>])` | Eager conditional (both branches evaluated). |
| IFERROR | `IFERROR(<value>, <value_if_error>)` | Alternate value on error. |
| NOT | `NOT(<logical>)` | Inverts logical value. |
| OR | `OR(<logical1>, <logical2>)` | TRUE if either is TRUE. |
| SWITCH | `SWITCH(<expr>, <val1>, <result1>[, ...][, <else>])` | Match expression to value list. |
| TRUE | `TRUE()` | Returns TRUE. |

---

## Math and Trigonometry Functions

### Basic Arithmetic

| Function | Syntax | Description |
|----------|--------|-------------|
| ABS | `ABS(<number>)` | Absolute value. |
| DIVIDE | `DIVIDE(<numerator>, <denominator>[, <alt>])` | Safe division (handles div/0). |
| MOD | `MOD(<number>, <divisor>)` | Remainder after division. |
| POWER | `POWER(<number>, <power>)` | Number raised to a power. |
| QUOTIENT | `QUOTIENT(<numerator>, <denominator>)` | Integer portion of division. |
| SIGN | `SIGN(<number>)` | Sign of number (+1, 0, -1). |
| SQRT | `SQRT(<number>)` | Square root. |
| SQRTPI | `SQRTPI(<number>)` | Square root of (number * pi). |

### Rounding

| Function | Syntax | Description |
|----------|--------|-------------|
| CEILING | `CEILING(<number>, <significance>)` | Round up to multiple. |
| EVEN | `EVEN(<number>)` | Round up to nearest even. |
| FLOOR | `FLOOR(<number>, <significance>)` | Round down to multiple. |
| INT | `INT(<number>)` | Round down to integer. |
| ISO.CEILING | `ISO.CEILING(<number>[, <significance>])` | Round up (ISO standard). |
| MROUND | `MROUND(<number>, <multiple>)` | Round to multiple. |
| ODD | `ODD(<number>)` | Round up to nearest odd. |
| ROUND | `ROUND(<number>, <num_digits>)` | Round to digits. |
| ROUNDDOWN | `ROUNDDOWN(<number>, <num_digits>)` | Round down. |
| ROUNDUP | `ROUNDUP(<number>, <num_digits>)` | Round up. |
| TRUNC | `TRUNC(<number>[, <num_digits>])` | Truncate decimal. |

### Exponential and Logarithmic

| Function | Syntax | Description |
|----------|--------|-------------|
| EXP | `EXP(<number>)` | e raised to power. |
| LN | `LN(<number>)` | Natural logarithm. |
| LOG | `LOG(<number>[, <base>])` | Logarithm to base. |
| LOG10 | `LOG10(<number>)` | Base-10 logarithm. |

### Combinatorics

| Function | Syntax | Description |
|----------|--------|-------------|
| FACT | `FACT(<number>)` | Factorial. |
| GCD | `GCD(<number1>, <number2>[, ...])` | Greatest common divisor. |
| LCM | `LCM(<number1>, <number2>[, ...])` | Least common multiple. |

### Trigonometric

| Function | Syntax | Description |
|----------|--------|-------------|
| ACOS | `ACOS(<number>)` | Arccosine. |
| ACOSH | `ACOSH(<number>)` | Inverse hyperbolic cosine. |
| ACOT | `ACOT(<number>)` | Arccotangent. |
| ACOTH | `ACOTH(<number>)` | Inverse hyperbolic cotangent. |
| ASIN | `ASIN(<number>)` | Arcsine. |
| ASINH | `ASINH(<number>)` | Inverse hyperbolic sine. |
| ATAN | `ATAN(<number>)` | Arctangent. |
| ATANH | `ATANH(<number>)` | Inverse hyperbolic tangent. |
| COS | `COS(<number>)` | Cosine. |
| COSH | `COSH(<number>)` | Hyperbolic cosine. |
| COT | `COT(<number>)` | Cotangent. |
| COTH | `COTH(<number>)` | Hyperbolic cotangent. |
| DEGREES | `DEGREES(<angle>)` | Radians to degrees. |
| PI | `PI()` | Value of Pi. |
| RADIANS | `RADIANS(<angle>)` | Degrees to radians. |
| SIN | `SIN(<number>)` | Sine. |
| SINH | `SINH(<number>)` | Hyperbolic sine. |
| TAN | `TAN(<number>)` | Tangent. |
| TANH | `TANH(<number>)` | Hyperbolic tangent. |

### Random and Conversion

| Function | Syntax | Description |
|----------|--------|-------------|
| RAND | `RAND()` | Random number [0, 1). |
| RANDBETWEEN | `RANDBETWEEN(<bottom>, <top>)` | Random number in range. |
| CONVERT | `CONVERT(<expression>, <dataType>)` | Data type conversion. |
| CURRENCY | `CURRENCY(<value>)` | Convert to currency type. |

---

## Statistical Functions

### Descriptive Statistics

| Function | Syntax | Description |
|----------|--------|-------------|
| GEOMEAN | `GEOMEAN(<column>)` | Geometric mean. |
| GEOMEANX | `GEOMEANX(<table>, <expression>)` | Geometric mean of expression. |
| MEDIAN | `MEDIAN(<column>)` | Median of column. |
| MEDIANX | `MEDIANX(<table>, <expression>)` | Median of expression. |
| PERCENTILE.EXC | `PERCENTILE.EXC(<column>, <k>)` | k-th percentile (exclusive). |
| PERCENTILE.INC | `PERCENTILE.INC(<column>, <k>)` | k-th percentile (inclusive). |
| PERCENTILEX.EXC | `PERCENTILEX.EXC(<table>, <expr>, <k>)` | Percentile of expression (exclusive). |
| PERCENTILEX.INC | `PERCENTILEX.INC(<table>, <expr>, <k>)` | Percentile of expression (inclusive). |

### Variance and Standard Deviation

| Function | Syntax | Description |
|----------|--------|-------------|
| STDEV.P | `STDEV.P(<column>)` | Std dev of entire population. |
| STDEV.S | `STDEV.S(<column>)` | Std dev of sample. |
| STDEVX.P | `STDEVX.P(<table>, <expression>)` | Std dev of population (expression). |
| STDEVX.S | `STDEVX.S(<table>, <expression>)` | Std dev of sample (expression). |
| VAR.P | `VAR.P(<column>)` | Variance of entire population. |
| VAR.S | `VAR.S(<column>)` | Variance of sample. |
| VARX.P | `VARX.P(<table>, <expression>)` | Variance of population (expression). |
| VARX.S | `VARX.S(<table>, <expression>)` | Variance of sample (expression). |

### Ranking and Sampling

| Function | Syntax | Description |
|----------|--------|-------------|
| RANK.EQ | `RANK.EQ(<value>, <column>[, <order>])` | Ranking in a list. |
| RANKX | `RANKX(<table>, <expr>[, <val>[, <order>[, <ties>]]])` | Ranking per table row. |
| SAMPLE | `SAMPLE(<n>, <table>, <orderBy>[, <order>][, ...])` | Sample N rows. |

### Regression

| Function | Syntax | Description |
|----------|--------|-------------|
| LINEST | `LINEST(<columnY>, <columnX>[, <const>])` | Least Squares line fit. |
| LINESTX | `LINESTX(<table>, <exprY>, <exprX>[, <const>])` | Least Squares for expressions. |

### Combinatorics

| Function | Syntax | Description |
|----------|--------|-------------|
| COMBIN | `COMBIN(<number>, <number_chosen>)` | Combinations. |
| COMBINA | `COMBINA(<number>, <number_chosen>)` | Combinations with repetitions. |
| PERMUT | `PERMUT(<number>, <number_chosen>)` | Permutations. |

### Probability Distributions

| Function | Syntax | Description |
|----------|--------|-------------|
| BETA.DIST | `BETA.DIST(<x>, <alpha>, <beta>, <cum>[, <A>][, <B>])` | Beta distribution. |
| BETA.INV | `BETA.INV(<prob>, <alpha>, <beta>[, <A>][, <B>])` | Inverse beta CDF. |
| CHISQ.DIST | `CHISQ.DIST(<x>, <df>, <cumulative>)` | Chi-squared distribution. |
| CHISQ.DIST.RT | `CHISQ.DIST.RT(<x>, <df>)` | Right-tailed chi-squared. |
| CHISQ.INV | `CHISQ.INV(<prob>, <df>)` | Inverse left-tailed chi-squared. |
| CHISQ.INV.RT | `CHISQ.INV.RT(<prob>, <df>)` | Inverse right-tailed chi-squared. |
| CONFIDENCE.NORM | `CONFIDENCE.NORM(<alpha>, <stdev>, <size>)` | Confidence interval (normal). |
| CONFIDENCE.T | `CONFIDENCE.T(<alpha>, <stdev>, <size>)` | Confidence interval (t-dist). |
| EXPON.DIST | `EXPON.DIST(<x>, <lambda>, <cumulative>)` | Exponential distribution. |
| NORM.DIST | `NORM.DIST(<x>, <mean>, <stdev>, <cum>)` | Normal distribution. |
| NORM.INV | `NORM.INV(<prob>, <mean>, <stdev>)` | Inverse normal CDF. |
| NORM.S.DIST | `NORM.S.DIST(<z>, <cumulative>)` | Standard normal distribution. |
| NORM.S.INV | `NORM.S.INV(<probability>)` | Inverse standard normal. |
| POISSON.DIST | `POISSON.DIST(<x>, <mean>, <cumulative>)` | Poisson distribution. |
| T.DIST | `T.DIST(<x>, <df>, <cumulative>)` | Left-tailed t-distribution. |
| T.DIST.2T | `T.DIST.2T(<x>, <df>)` | Two-tailed t-distribution. |
| T.DIST.RT | `T.DIST.RT(<x>, <df>)` | Right-tailed t-distribution. |
| T.INV | `T.INV(<prob>, <df>)` | Left-tailed inverse t-dist. |
| T.INV.2T | `T.INV.2T(<prob>, <df>)` | Two-tailed inverse t-dist. |

---

## Table Manipulation Functions

### Table Construction

| Function | Syntax | Description |
|----------|--------|-------------|
| DATATABLE | `DATATABLE(<name>, <type>[, ...], <data>)` | Inline data declaration. |
| ROW | `ROW(<name>, <expression>[, ...])` | Single-row table. |
| Table Constructor | `{<scalarExpr>[, ...]}` | Inline table syntax. |
| GENERATESERIES | `GENERATESERIES(<start>, <end>[, <inc>])` | Arithmetic series table. |

### Column Operations

| Function | Syntax | Description |
|----------|--------|-------------|
| ADDCOLUMNS | `ADDCOLUMNS(<table>, <name>, <expr>[, ...])` | Add calculated columns. |
| SELECTCOLUMNS | `SELECTCOLUMNS(<table>, <name>, <expr>[, ...])` | Select/calculate columns. |

### Joins and Set Operations

| Function | Syntax | Description |
|----------|--------|-------------|
| CROSSJOIN | `CROSSJOIN(<table1>, <table2>[, ...])` | Cartesian product. |
| EXCEPT | `EXCEPT(<table1>, <table2>)` | Rows in table1 not in table2. |
| INTERSECT | `INTERSECT(<table1>, <table2>)` | Row intersection. |
| NATURALINNERJOIN | `NATURALINNERJOIN(<left>, <right>)` | Inner join. |
| NATURALLEFTOUTERJOIN | `NATURALLEFTOUTERJOIN(<left>, <right>)` | Left outer join. |
| UNION | `UNION(<table1>, <table2>[, ...])` | Union of tables. |

### Generation

| Function | Syntax | Description |
|----------|--------|-------------|
| GENERATE | `GENERATE(<table1>, <table2>)` | Cartesian product with row context. |
| GENERATEALL | `GENERATEALL(<table1>, <table2>)` | Like GENERATE, includes empty. |

### Summarization

| Function | Syntax | Description |
|----------|--------|-------------|
| GROUPBY | `GROUPBY(<table>[, <groupCol>...][, <name>, <expr>...])` | Group without implicit CALCULATE. |
| SUMMARIZE | `SUMMARIZE(<table>, <groupCol>[, ...][, <name>, <expr>...])` | Summary with totals. |
| SUMMARIZECOLUMNS | `SUMMARIZECOLUMNS(<groupCol>[, ...][, <filter>][, <name>, <expr>...])` | Summary over groups. |
| ROLLUP | `ROLLUP(<groupCol>[, ...])` | Add rollup rows. |
| ROLLUPADDISSUBTOTAL | `ROLLUPADDISSUBTOTAL(<groupCol>, <name>[, ...])` | Add subtotals. |
| ROLLUPISSUBTOTAL | `ROLLUPISSUBTOTAL(<groupCol>, <isSubtotalCol>)` | Pair rollup with subtotal. |
| ROLLUPGROUP | `ROLLUPGROUP(<groupCol>[, ...])` | Grouped rollup rows. |
| IGNORE | `IGNORE(<measure_expression>)` | Omit from BLANK evaluation. |

### Distinct and Values

| Function | Syntax | Description |
|----------|--------|-------------|
| DISTINCT (column) | `DISTINCT(<column>)` | Distinct column values. |
| DISTINCT (table) | `DISTINCT(<table>)` | Remove duplicate rows. |
| VALUES | `VALUES(<table_or_column>)` | Distinct values with blank row. |

### Other

| Function | Syntax | Description |
|----------|--------|-------------|
| ADDMISSINGITEMS | `ADDMISSINGITEMS(<showAllCol>[, ...], <table>[, ...])` | Add missing item combos. |
| CURRENTGROUP | `CURRENTGROUP()` | Rows from GROUPBY table. |
| DETAILROWS | `DETAILROWS(<measure>)` | Evaluate Detail Rows Expression. |
| FILTERS | `FILTERS(<columnName>)` | Table of direct filter values. |
| SUBSTITUTEWITHINDEX | `SUBSTITUTEWITHINDEX(<table>, <indexCol>, <semijoin>[, ...])` | Left semijoin with index. |
| TOPN | `TOPN(<n>, <table>[, <orderBy>[, <order>]...])` | Top N rows. |
| TREATAS | `TREATAS(<tableExpr>, <column>[, ...])` | Apply table as filter. |

---

## Text Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| COMBINEVALUES | `COMBINEVALUES(<delimiter>, <expr1>, <expr2>[, ...])` | Join strings with delimiter. |
| CONCATENATE | `CONCATENATE(<text1>, <text2>)` | Join two strings. |
| CONCATENATEX | `CONCATENATEX(<table>, <expr>[, <delim>[, <orderBy>[, <order>]]])` | Concatenate per row. |
| EXACT | `EXACT(<text1>, <text2>)` | Case-sensitive comparison. |
| FIND | `FIND(<find>, <within>[, <start>[, <notFound>]])` | Position (case-sensitive). |
| FIXED | `FIXED(<number>[, <decimals>[, <no_commas>]])` | Number to text. |
| FORMAT | `FORMAT(<value>, <format_string>)` | Format as text. |
| LEFT | `LEFT(<text>[, <num_chars>])` | Characters from start. |
| LEN | `LEN(<text>)` | String length. |
| LOWER | `LOWER(<text>)` | To lowercase. |
| MID | `MID(<text>, <start>, <num_chars>)` | Substring from middle. |
| REPLACE | `REPLACE(<old_text>, <start>, <num_chars>, <new_text>)` | Replace by position. |
| REPT | `REPT(<text>, <num_times>)` | Repeat text. |
| RIGHT | `RIGHT(<text>[, <num_chars>])` | Characters from end. |
| SEARCH | `SEARCH(<find>, <within>[, <start>[, <notFound>]])` | Position (case-insensitive). |
| SUBSTITUTE | `SUBSTITUTE(<text>, <old>, <new>[, <instance>])` | Replace by match. |
| TRIM | `TRIM(<text>)` | Remove extra spaces. |
| UNICHAR | `UNICHAR(<number>)` | Unicode char from code. |
| UNICODE | `UNICODE(<text>)` | Code of first char. |
| UPPER | `UPPER(<text>)` | To uppercase. |
| VALUE | `VALUE(<text>)` | Text to number. |

---

## Relationship Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| CROSSFILTER | `CROSSFILTER(<col1>, <col2>, <direction>)` | Set cross-filter direction (None, OneWay, Both). |
| RELATED | `RELATED(<column>)` | Value from related table (many-to-one). |
| RELATEDTABLE | `RELATEDTABLE(<table>)` | Related table rows (one-to-many). |
| USERELATIONSHIP | `USERELATIONSHIP(<col1>, <col2>)` | Activate inactive relationship. |

---

## Financial Functions

### Loan and Investment

| Function | Syntax | Description |
|----------|--------|-------------|
| FV | `FV(<rate>, <nper>, <pmt>[, <pv>[, <type>]])` | Future value. |
| PV | `PV(<rate>, <nper>, <pmt>[, <fv>[, <type>]])` | Present value. |
| PMT | `PMT(<rate>, <nper>, <pv>[, <fv>[, <type>]])` | Loan payment. |
| IPMT | `IPMT(<rate>, <per>, <nper>, <pv>[, <fv>[, <type>]])` | Interest for period. |
| PPMT | `PPMT(<rate>, <per>, <nper>, <pv>[, <fv>[, <type>]])` | Principal for period. |
| ISPMT | `ISPMT(<rate>, <per>, <nper>, <pv>)` | Interest with even principal. |
| NPER | `NPER(<rate>, <pmt>, <pv>[, <fv>[, <type>]])` | Number of periods. |
| RATE | `RATE(<nper>, <pmt>, <pv>[, <fv>[, <type>[, <guess>]]])` | Interest rate per period. |
| CUMIPMT | `CUMIPMT(<rate>, <nper>, <pv>, <start>, <end>, <type>)` | Cumulative interest. |
| CUMPRINC | `CUMPRINC(<rate>, <nper>, <pv>, <start>, <end>, <type>)` | Cumulative principal. |
| PDURATION | `PDURATION(<rate>, <pv>, <fv>)` | Periods to reach value. |
| RRI | `RRI(<nper>, <pv>, <fv>)` | Equivalent interest rate. |

### Interest Rate Conversion

| Function | Syntax | Description |
|----------|--------|-------------|
| EFFECT | `EFFECT(<nominal_rate>, <npery>)` | Effective annual rate. |
| NOMINAL | `NOMINAL(<effect_rate>, <npery>)` | Nominal annual rate. |
| INTRATE | `INTRATE(<settl>, <mat>, <invest>, <redmpt>[, <basis>])` | Interest rate for security. |

### Depreciation

| Function | Syntax | Description |
|----------|--------|-------------|
| AMORDEGRC | `AMORDEGRC(<cost>, <date>, <first>, <salvage>, <period>, <rate>[, <basis>])` | Depreciation with coefficient. |
| AMORLINC | `AMORLINC(<cost>, <date>, <first>, <salvage>, <period>, <rate>[, <basis>])` | Linear depreciation. |
| DB | `DB(<cost>, <salvage>, <life>, <period>[, <month>])` | Fixed-declining balance. |
| DDB | `DDB(<cost>, <salvage>, <life>, <period>[, <factor>])` | Double-declining balance. |
| SLN | `SLN(<cost>, <salvage>, <life>)` | Straight-line. |
| SYD | `SYD(<cost>, <salvage>, <life>, <per>)` | Sum-of-years digits. |
| VDB | `VDB(<cost>, <salvage>, <life>, <start>, <end>[, <factor>[, <no_switch>]])` | Variable declining balance. |

### Bond Pricing

| Function | Syntax | Description |
|----------|--------|-------------|
| PRICE | `PRICE(<settl>, <mat>, <rate>, <yld>, <redmpt>, <freq>[, <basis>])` | Bond price. |
| PRICEDISC | `PRICEDISC(<settl>, <mat>, <disc>, <redmpt>[, <basis>])` | Discounted security price. |
| PRICEMAT | `PRICEMAT(<settl>, <mat>, <issue>, <rate>, <yld>[, <basis>])` | Price at maturity. |
| DISC | `DISC(<settl>, <mat>, <pr>, <redmpt>[, <basis>])` | Discount rate. |
| RECEIVED | `RECEIVED(<settl>, <mat>, <invest>, <disc>[, <basis>])` | Amount at maturity. |

### Bond Yield

| Function | Syntax | Description |
|----------|--------|-------------|
| YIELD | `YIELD(<settl>, <mat>, <rate>, <pr>, <redmpt>, <freq>[, <basis>])` | Bond yield. |
| YIELDDISC | `YIELDDISC(<settl>, <mat>, <pr>, <redmpt>[, <basis>])` | Discounted yield. |
| YIELDMAT | `YIELDMAT(<settl>, <mat>, <issue>, <rate>, <pr>[, <basis>])` | Yield at maturity. |

### Duration

| Function | Syntax | Description |
|----------|--------|-------------|
| DURATION | `DURATION(<settl>, <mat>, <coupon>, <yld>, <freq>[, <basis>])` | Macauley duration. |
| MDURATION | `MDURATION(<settl>, <mat>, <coupon>, <yld>, <freq>[, <basis>])` | Modified duration. |

### Coupon Functions

| Function | Syntax | Description |
|----------|--------|-------------|
| COUPDAYBS | `COUPDAYBS(<settl>, <mat>, <freq>[, <basis>])` | Days from coupon start. |
| COUPDAYS | `COUPDAYS(<settl>, <mat>, <freq>[, <basis>])` | Days in coupon period. |
| COUPDAYSNC | `COUPDAYSNC(<settl>, <mat>, <freq>[, <basis>])` | Days to next coupon. |
| COUPNCD | `COUPNCD(<settl>, <mat>, <freq>[, <basis>])` | Next coupon date. |
| COUPNUM | `COUPNUM(<settl>, <mat>, <freq>[, <basis>])` | Number of coupons. |
| COUPPCD | `COUPPCD(<settl>, <mat>, <freq>[, <basis>])` | Previous coupon date. |

### Accrued Interest

| Function | Syntax | Description |
|----------|--------|-------------|
| ACCRINT | `ACCRINT(<issue>, <first_int>, <settl>, <rate>, <par>, <freq>[, <basis>[, <calc>]])` | Accrued interest (periodic). |
| ACCRINTM | `ACCRINTM(<issue>, <settl>, <rate>, <par>[, <basis>])` | Accrued interest (maturity). |

### Dollar Conversion

| Function | Syntax | Description |
|----------|--------|-------------|
| DOLLARDE | `DOLLARDE(<frac_dollar>, <fraction>)` | Fraction to decimal. |
| DOLLARFR | `DOLLARFR(<dec_dollar>, <fraction>)` | Decimal to fraction. |

### Treasury Bill

| Function | Syntax | Description |
|----------|--------|-------------|
| TBILLEQ | `TBILLEQ(<settl>, <mat>, <discount>)` | T-bill equivalent yield. |
| TBILLPRICE | `TBILLPRICE(<settl>, <mat>, <discount>)` | T-bill price. |
| TBILLYIELD | `TBILLYIELD(<settl>, <mat>, <pr>)` | T-bill yield. |

### Odd Period Securities

| Function | Syntax | Description |
|----------|--------|-------------|
| ODDFPRICE | `ODDFPRICE(<settl>, <mat>, <issue>, <first_cpn>, <rate>, <yld>, <redmpt>, <freq>[, <basis>])` | Odd first period price. |
| ODDFYIELD | `ODDFYIELD(<settl>, <mat>, <issue>, <first_cpn>, <rate>, <pr>, <redmpt>, <freq>[, <basis>])` | Odd first period yield. |
| ODDLPRICE | `ODDLPRICE(<settl>, <mat>, <last_int>, <rate>, <yld>, <redmpt>, <freq>[, <basis>])` | Odd last period price. |
| ODDLYIELD | `ODDLYIELD(<settl>, <mat>, <last_int>, <rate>, <pr>, <redmpt>, <freq>[, <basis>])` | Odd last period yield. |

### Cash Flow Analysis

| Function | Syntax | Description |
|----------|--------|-------------|
| XIRR | `XIRR(<table>, <values>, <dates>[, <guess>])` | IRR for non-periodic cash flows. |
| XNPV | `XNPV(<table>, <values>, <dates>, <rate>)` | NPV for non-periodic cash flows. |

---

> Source: Microsoft Learn - DAX Function Reference
> https://learn.microsoft.com/en-us/dax/dax-function-reference
