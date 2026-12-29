"""What the Tennessee lake pages say. Numbers in {braces} come from the daily readings; everything else is sourced on the page."""
STATE, SITE, BASE = 'Tennessee', 'Tennessee Information', 'https://tennesseeinformation.com'
import lakes_util as E
from datetime import date
ft, nice = E.ft, E.nice
TVA = 'https://www.tva.com/environment/lake-levels/'
HYDRO = 'https://www.tva.com/energy/our-power-system/hydroelectric/'
_W = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'
PHOTO = {'douglas-lake': (_W + 'e/eb/Douglas_Lake%2C_Dandridge%2C_TN_-_53412712763.jpg/960px-Douglas_Lake%2C_Dandridge%2C_TN_-_53412712763.jpg', 960, 720, 'Douglas Lake at Dandridge', 'w_lemay', 'CC BY-SA 2.0', 'https://commons.wikimedia.org/wiki/File:Douglas_Lake,_Dandridge,_TN_-_53412712763.jpg'),
         'cherokee-lake': (_W + '3/3a/Cherokee_Lake_view_from_Panther_Creek_State_Park_pano.jpg/960px-Cherokee_Lake_view_from_Panther_Creek_State_Park_pano.jpg', 960, 300, 'Cherokee Lake from Panther Creek State Park', 'AppalachianCentrist', 'CC BY-SA 4.0', 'https://commons.wikimedia.org/wiki/File:Cherokee_Lake_view_from_Panther_Creek_State_Park_pano.jpg')}


def guide_table(k, name):
    """First of each month: TVA's guide and expected range next to the last two years."""
    by = {d: v for d, v in k.series}; rows = []
    for m in range(1, 13):
        g = k.guide[f'{m:02d}-01']; a, b = by.get(date(k.year - 1, m, 1)), by.get(date(k.year, m, 1))
        rows.append([f'{E.MONTHS[m - 1]} 1', f'<strong>{ft(g[0])}</strong>', f'{ft(g[1])} to {ft(g[2])}', ft(a) if a else '&ndash;', ft(b) if b else '&ndash;'])
    return E.table(['Date', name, 'Range TVA expects', str(k.year - 1), str(k.year)], rows, (1, 3, 4), (0, 2))


def peak(k):
    v = k.years[k.done]; return f'In {k.done} the lake peaked at {ft(v[0][0])} feet on {nice(v[0][1]).rsplit(",", 1)[0]}, and its low was {ft(v[1][0])} on {nice(v[1][1]).rsplit(",", 1)[0]}.'


GUIDE = ('<p>The flood guide is not a promise. It marks how full the lake can be on a given date while still leaving room to catch a flood. TVA tries to keep the lake close to it from June 1 through Labor Day, then lets the water down in fall. In a dry spring the lake can stay well below it all summer.</p>')


def norris(k, S):
    return {
        'intro': 'Norris Lake is the Tennessee Valley Authority&rsquo;s first reservoir, behind Norris Dam on the Clinch River north of Knoxville. TVA fills it by early summer and lowers it in fall to make room for winter and spring rain.',
        'sections': [
            ('guide', 'TVA&rsquo;s guide', 'Where Norris Lake should be, month by month', guide_table(k, 'Flood guide') + GUIDE + f'<p>{peak(k)}</p>'),
            ('range', 'Summer and winter', 'Summer pool and winter pool', '<p>The flood guide is 1,020 feet from May through October and 1,000 feet in winter. In a year with normal rain, TVA says the lake drops about 29 feet between summer and winter. The top of the dam&rsquo;s gates is at 1,034 feet.</p>'
             '<p>Shallow coves can be muddy or dry by December. If you are renting a dock or choosing a cabin for an off-season trip, ask whether it has water in winter.</p>'),
            ('size', 'About the lake', 'How big is Norris Lake?', '<p>Norris covers 33,840 acres with 809 miles of shoreline. The dam was built from 1933 to 1936 and is 265 feet high. The lake can store 1,113,000 acre-feet of floodwater.</p>')],
        'faq': [('What is full pool at Norris Lake?', '1,020 feet above sea level is the summer level TVA aims for. In winter the flood guide is 1,000 feet.'), ('When does Norris Lake go down?', 'TVA starts lowering it after Labor Day. It is usually lowest between December and February.'), ('When is Norris Lake full?', 'Late May to August in a normal year. In dry years it may never reach 1,020 feet.')],
        'sources': [('Tennessee Valley Authority: Norris lake levels', TVA + 'norris'), ('Tennessee Valley Authority: Norris Dam and reservoir', HYDRO + 'norris'), ('Tennessee Valley Authority: how lake levels are managed', TVA + 'how-tva-manages-water-levels')]}


def douglas(k, S):
    return {
        'intro': 'Douglas Lake is a Tennessee Valley Authority reservoir on the French Broad River near Dandridge and Sevierville, at the edge of the Smokies. It has one of the biggest yearly swings of any lake in Tennessee.',
        'sections': [
            ('swing', 'The 44-foot swing', 'Why Douglas Lake drops so far', '<p>In a year with average rain, TVA says the level varies about 44 feet between summer and winter. The French Broad drains a wide stretch of the southern mountains, so TVA empties much of the lake each fall to have room for floods: 1,082,000 acre-feet of it.</p>'
             '<p>So a low lake with wide muddy banks in January is normal for Douglas, not a sign of drought. Check your ramp or dock before a winter trip.</p>'),
            ('guide', 'TVA&rsquo;s guide', 'Where Douglas Lake should be, month by month', guide_table(k, 'Flood guide') + GUIDE + f'<p>{peak(k)}</p>'),
            ('size', 'About the lake', 'How big is Douglas Lake?', '<p>Douglas covers about 28,420 acres, has 513 miles of shoreline and reaches about 43 miles upriver from the dam. The dam was a wartime rush job. Work began in February 1942 and took 12 months and 17 days.</p>')],
        'faq': [('What is full pool at Douglas Lake?', 'The flood guide reaches 994 feet above sea level on June 1, then eases to 991.5 feet for late summer. In winter it is 954 feet.'), ('When is the best time to visit Douglas Lake?', 'June to August for boating, when the lake is highest. Water starts to drop faster after Labor Day.'), ('When does TVA raise Douglas Lake?', 'It starts filling in mid to late March and aims to be near its highest level by June 1.')],
        'sources': [('Tennessee Valley Authority: Douglas lake levels', TVA + 'douglas'), ('Tennessee Valley Authority: Douglas Dam and reservoir', HYDRO + 'douglas'), ('Tennessee Valley Authority: how lake levels are managed', TVA + 'how-tva-manages-water-levels')]}


def cherokee(k, S):
    return {
        'intro': 'Cherokee Lake is a Tennessee Valley Authority reservoir on the Holston River, between Morristown, Jefferson City and Bean Station. It fills for summer and drops through the fall like the other mountain reservoirs.',
        'sections': [
            ('guide', 'TVA&rsquo;s guide', 'Where Cherokee Lake should be, month by month', guide_table(k, 'Flood guide') + GUIDE + f'<p>{peak(k)}</p>'),
            ('range', 'Summer and winter', 'Summer pool and winter pool', '<p>The flood guide peaks at 1,071 feet on June 1, holds at 1,069 through early fall and falls to 1,045 for winter. In a normal year TVA says the lake moves about 30 feet between summer and winter.</p>'
             '<p>If you are renting a dock or planning an off-season trip, ask whether there is water at that spot in winter.</p>'),
            ('size', 'About the lake', 'How big is Cherokee Lake?', '<p>Cherokee covers about 28,780 acres with nearly 400 miles of shoreline. The dam, 175 feet high and 6,760 feet long, was started on August 1, 1940 and finished on December 5, 1941. The lake can hold back 749,400 acre-feet of floodwater.</p>')],
        'faq': [('What is full pool at Cherokee Lake?', 'The flood guide reaches 1,071 feet above sea level on June 1 and stays at 1,069 feet for the rest of the summer. The winter level is 1,045 feet.'), ('When does Cherokee Lake go down?', 'TVA lowers it from Labor Day into December.'), ('What river is Cherokee Lake on?', 'The Holston River, 52 miles upstream from where it meets the French Broad River to form the Tennessee River.')],
        'sources': [('Tennessee Valley Authority: Cherokee lake levels', TVA + 'cherokee'), ('Tennessee Valley Authority: Cherokee Dam and reservoir', HYDRO + 'cherokee'), ('Tennessee Valley Authority: how lake levels are managed', TVA + 'how-tva-manages-water-levels')]}


def kentucky(k, S):
    return {
        'intro': 'Kentucky Lake is the last reservoir on the Tennessee River. The dam is in Kentucky, but the lake runs 184 miles south through West Tennessee, past Paris Landing, New Johnsonville and Savannah.',
        'sections': [
            ('range', 'Only 5 feet', 'Why Kentucky Lake moves only about 5 feet', '<p>TVA aims for about 359 feet in summer and 354 in winter. Barges use the lake all year, so it can&rsquo;t be drained like the mountain reservoirs in East Tennessee. Five feet still matters, because much of the lake is shallow and wide.</p>'
             '<p>Floods are the exception. The lake can store 4,008,000 acre-feet, more than 2.5 times as much as any other TVA reservoir, and it can rise well above its usual range when the Ohio and Mississippi rivers are high.</p>'),
            ('guide', 'TVA&rsquo;s guide', 'Where Kentucky Lake should be, month by month', guide_table(k, 'Guide level') + f'<p>The lake rises in April and starts down in early July, two months before the mountain lakes. {peak(k)}</p>'),
            ('size', 'About the lake', 'How big is Kentucky Lake?', '<p>It covers about 160,300 acres and has 2,064 miles of shoreline, making it the largest lake touching Tennessee. Kentucky Dam was built from 1938 to 1944 and is 206 feet high. A canal near the dam connects it to Lake Barkley, so the two lakes stay at nearly the same level.</p>')],
        'faq': [('What is summer pool at Kentucky Lake?', '359 feet above sea level. Winter pool is 354 feet.'), ('When does Kentucky Lake drop to winter pool?', 'It starts down in early July and is close to winter pool by October or November.'), ('Is Kentucky Lake in Tennessee?', 'Much of it is. The dam is near Grand Rivers, Kentucky, and the lake stretches south across the western part of Tennessee.')],
        'sources': [('Tennessee Valley Authority: Kentucky lake levels', TVA + 'kentucky'), ('Tennessee Valley Authority: Kentucky Dam and reservoir', HYDRO + 'kentucky')]}


def _third(k):
    g = k.guide.get(k.day.strftime('%m-%d')) or k.guide['02-28']; return ('TVA expects today', f'{ft(g[1])} to {ft(g[2])} ft')


def _lake(name, code, text, towns, counties, card, title, desc, ref='TVA&rsquo;s flood guide', label='TVA flood guide'):
    return dict(name=name, title=title, h1=f'{name} level', source=('tva', code), agency='Tennessee Valley Authority', desc=desc, ref=None, ref_name=ref, ref_label=label, ref_when=' for this date', ref_on_chart=True, third=_third, text=text, towns=towns, counties=counties, card=card)


LAKES = {
    'douglas-lake': _lake('Douglas Lake', 'DUGT1', douglas, ['dandridge', 'sevierville', 'baneberry', 'white-pine', 'newport'], ['Jefferson', 'Sevier', 'Cocke'], 'The French Broad reservoir near the Smokies, with a swing of about 44 feet a year.',
        'Douglas Lake Level Today: Water Level, TVA Guide & Chart', 'Douglas Lake level today from TVA, how it compares with the flood guide for this date, a 12-month chart, a month-by-month table and why it drops 44 feet.'),
    'norris-lake': _lake('Norris Lake', 'NRST1', norris, ['norris', 'rocky-top', 'la-follette', 'caryville', 'jacksboro', 'maynardville', 'new-tazewell'], ['Anderson', 'Campbell', 'Union', 'Claiborne'], 'TVA&rsquo;s first reservoir, north of Knoxville: summer pool, winter pool and TVA&rsquo;s guide for each month.',
        'Norris Lake Level Today: Water Level, TVA Guide & Chart', 'Norris Lake level today from TVA, how it compares with the flood guide for this date, a 12-month chart, summer and winter pool, and a month-by-month table.'),
    'cherokee-lake': _lake('Cherokee Lake', 'CRKT1', cherokee, ['jefferson-city', 'morristown', 'bean-station', 'rutledge', 'mooresburg', 'new-market'], ['Grainger', 'Jefferson', 'Hamblen', 'Hawkins'], 'The Holston River lake near Morristown, and how it moves about 30 feet between summer and winter.',
        'Cherokee Lake Level Today: Water Level, TVA Guide & Chart', 'Cherokee Lake level today from TVA, how it compares with the flood guide for this date, a 12-month chart, summer and winter pool, and monthly TVA targets.'),
    'kentucky-lake': _lake('Kentucky Lake', 'KYDK2', kentucky, ['paris', 'big-sandy', 'camden', 'new-johnsonville', 'dover', 'waverly', 'parsons', 'savannah'], ['Henry', 'Stewart', 'Benton', 'Humphreys', 'Decatur', 'Hardin'], 'The big West Tennessee lake that moves only about 5 feet between summer and winter pool.',
        'Kentucky Lake Level Today: Summer & Winter Pool, Chart', 'Kentucky Lake level today from TVA, how it compares with the guide level for this date, a 12-month chart, summer and winter pool, and a month-by-month table.', 'TVA&rsquo;s guide level', 'TVA guide level'),
}
OTHER = [(n, t, ('tva', c), TVA.rstrip('/')) for n, t, c, u in [('Chickamauga Lake', 'chattanooga', 'CKDT1', 'chickamauga'), ('Watts Bar Lake', 'spring-city', 'WBOT1', 'watts-bar'), ('Fort Loudoun Lake', 'lenoir-city', 'FLDT1', 'fort-loudoun'), ('Boone Lake', 'johnson-city', 'BOOT1', 'boone'),
    ('South Holston Lake', 'bristol', 'SHDT1', 'south-holston'), ('Watauga Lake', 'elizabethton', 'WTGT1', 'watauga'), ('Tims Ford Lake', 'winchester', 'TMFT1', 'tims-ford'), ('Normandy Lake', 'tullahoma', 'NRMT1', 'normandy'), ('Melton Hill Lake', 'oak-ridge', 'MHDT1', 'melton-hill'),
    ('Nickajack Lake', 'jasper', 'NKJT1', 'nickajack'), ('Pickwick Lake', 'savannah', 'PICT1', 'pickwick'), ('Parksville Lake', 'benton', 'OCAT1', 'ocoee-1')]] + [
    (n, t, ('corps', 'lrn', s), 'https://water.usace.army.mil/overview/lrn/locations/' + u) for n, t, s, u in [('Percy Priest Lake', 'smyrna', 'JPHT1-J_PERCY_PRIEST.Elev-Pool.Inst.1Hour.0.man-rev', 'jpht1'), ('Center Hill Lake', 'smithville', 'CEHT1-CENTER_HILL.Elev-Pool.Inst.1Hour.0.man-rev', 'ceht1'),
    ('Dale Hollow Lake', 'celina', 'DLHT1-DALE_HOLLOW.Elev-Pool.Inst.1Hour.0.man-rev', 'dlht1'), ('Cordell Hull Lake', 'carthage', 'COHT1-CORDELL_HULL.Elev-Pool.Inst.1Hour.0.man-rev', 'coht1')]]
HUB = dict(title='Tennessee Lake Levels Today: Norris, Douglas, Cherokee & More', desc='Tennessee lake levels today for 20 TVA and Corps of Engineers lakes, including Douglas, Norris, Cherokee, Kentucky, Percy Priest and Dale Hollow, updated daily.',
    sub='Water levels at {n} TVA and Corps of Engineers lakes, updated daily', agencies='the Tennessee Valley Authority and the U.S. Army Corps of Engineers',
    sections=lambda S: [('kinds', 'Which lakes drop', 'Which Tennessee lakes drop in winter?', '<p>It depends on the lake&rsquo;s job.</p><ul><li><strong>Mountain storage lakes</strong> (Norris, Douglas, Cherokee, South Holston, Watauga, Boone) are lowered in fall to catch floods. Douglas can drop about 44 feet.</li><li><strong>Main-river lakes</strong> (Fort Loudoun, Watts Bar, Chickamauga, Nickajack, Pickwick, Kentucky) carry barges, so they move only a few feet.</li>'
        '<li><strong>Cumberland River lakes</strong> (Percy Priest, Center Hill, Dale Hollow, Cordell Hull) are run by the Army Corps of Engineers, not TVA.</li></ul><p>For a winter trip, the main-river lakes are the safer bet for ramps and docks with water.</p>')],
    faq=[('When are Tennessee lakes full?', 'TVA works to fill its reservoirs for recreation between June 1 and Labor Day. How close each lake gets depends on spring rain.'), ('What is the largest lake in Tennessee?', 'Kentucky Lake, at about 160,300 acres, though its dam and northern end are in Kentucky.'),
         ('Where do these lake levels come from?', 'From the Tennessee Valley Authority for its reservoirs and the U.S. Army Corps of Engineers for the Cumberland River lakes. We refresh them once a day.')],
    sources=[('Tennessee Valley Authority: lake levels', 'https://www.tva.com/environment/lake-levels'), ('U.S. Army Corps of Engineers: Access to Water', 'https://water.usace.army.mil/')])
