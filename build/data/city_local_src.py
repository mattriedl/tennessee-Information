# Source for build/data/city_local.json: hand-researched local guides for the largest Tennessee cities.
# Run: python3 build/data/city_local_src.py  (writes build/data/city_local.json)
# Every section is original writing checked against the sources listed for each city.
# Keep facts stable (no prices, fares, hours or future plans) and point readers to the official source for anything that changes.
import json, os

UPDATED = '2026-12-28'

CITIES = {'nashville': {'intro': 'Nashville is Tennessee&rsquo;s capital, set on the Cumberland River in the middle of the state. Since 1963 the '
                        'city and Davidson County have shared one Metropolitan Government, so most of the county is governed as a single '
                        'city.',
               'areas': [('Downtown',
                          'The core between the Cumberland River and I-40, built around Broadway&rsquo;s music and nightlife, the Ryman '
                          'Auditorium and the Country Music Hall of Fame.'),
                         ('East Nashville',
                          'A large, creative area across the river from downtown with many early-1900s homes and smaller pockets such as '
                          'Five Points, Lockeland Springs and Inglewood.'),
                         ('Germantown',
                          'A historic neighborhood just northwest of downtown with Victorian buildings and roots in 19th-century German '
                          'immigration, now known for restaurants and shops.'),
                         ('The Gulch',
                          'An upscale district between downtown and the rail tracks with hotels, boutiques and restaurants, plus nearby '
                          'spots like the Frist Art Museum.'),
                         ('Midtown, Vanderbilt &amp; West End',
                          'The busy area around Vanderbilt University, with small music venues on Elliston Place and Centennial Park along '
                          'West End.'),
                         ('12South, Belmont &amp; Hillsboro Village',
                          'South-side neighborhoods with a walkable strip of shops and cafes on 12th Avenue South, Belmont University and '
                          'the Belcourt Theatre.'),
                         ('West Nashville', 'A wide spread of smaller communities including Sylvan Park and The Nations.')],
               'sections': [('Getting around',
                             ['Interstates 40, 65 and 24 all converge near downtown.',
                              'WeGo Public Transit runs the county&rsquo;s bus network, with frequent routes on the major corridors and '
                              'the main transfer hub at the Elizabeth Duff Transit Center at WeGo Central downtown.',
                              'The WeGo Star commuter train runs on weekday mornings and afternoons between Lebanon and Riverfront Station '
                              'downtown, stopping in Donelson, Hermitage and Mt. Juliet along the way.',
                              'WeGo also runs express commuter buses with park &amp; ride lots from surrounding counties into downtown.',
                              'Nashville International Airport (BNA), run by the Metropolitan Nashville Airport Authority, is the '
                              'city&rsquo;s commercial airport.']),
                            ('Where people work',
                             ['Health care is a big part of the local economy: HCA Healthcare is based in Nashville.',
                              'Vanderbilt University Medical Center describes itself as the largest non-governmental employer of Middle '
                              'Tennesseans.',
                              'Music Row is the hub of the music business, with record labels and recording studios.',
                              'As the state capital, Nashville is also the seat of Tennessee&rsquo;s state government.']),
                            ('Parks and the outdoors',
                             ['Metro Parks dates to 1901, when Watkins Park opened, and Centennial Park off West End joined the system in '
                              '1902.',
                              'Percy Warner and Edwin Warner parks together cover more than 3,100 acres, with about 12 miles of hiking '
                              'trails.',
                              'Shelby Bottoms Park is a 950-acre floodplain preserve with paved greenway paths and unpaved hiking trails.',
                              'Beaman Park in northwest Nashville is a 2,371-acre natural area with hiking trails from three trailheads.']),
                            ('Schools, colleges and hospitals',
                             ['Metro Nashville Public Schools serves the whole county; city and county school systems merged after Metro '
                              'government formed, and the first Metropolitan Board of Education met in 1964.',
                              'Colleges in the city include Vanderbilt, Belmont, Fisk, Lipscomb, Tennessee State and Trevecca Nazarene '
                              'universities, Meharry Medical College and Nashville State Community College.',
                              'Vanderbilt University Hospital is a Level 1 adult trauma center serving a large surrounding region.',
                              'Monroe Carell Jr. Children&rsquo;s Hospital at Vanderbilt provides pediatric care on the Vanderbilt '
                              'campus.']),
                            ('Events and local life',
                             ['CMA Fest takes over downtown each June, with daytime stages around the city center and nightly concerts at '
                              'Nissan Stadium; it began as Fan Fair in 1972.',
                              'The Grand Ole Opry has been broadcast on WSM radio since 1925 and plays at the Grand Ole Opry House, with '
                              'many shows downtown at the Ryman Auditorium.',
                              'Broadway is the heart of downtown&rsquo;s live music and nightlife, and Green Hills is home to the Bluebird '
                              'Cafe.',
                              'The Parthenon stands in Centennial Park off West End.']),
                            ('Good to know before you move',
                             ['Because of the 1963 consolidation, one Metro Council and mayor govern most of Davidson County, though a few '
                              'small incorporated communities kept their own charters.',
                              'WeGo Star service runs on weekdays only, so commuters from the east side should plan around its schedule.',
                              'Downtown and the Broadway area are busy with visitors, especially on weekends.',
                              'Comparing parts of town? Start with our <a href="/blog/nashville-neighborhoods/">Nashville neighborhoods '
                              'guide</a>.'])],
               'faq': [('Are Nashville and Davidson County the same government?',
                        'Mostly, yes. Since 1963 they have shared the Metropolitan Government of Nashville and Davidson County, though a '
                        'few small communities inside the county kept their own city charters.'),
                       ('Does Nashville have commuter rail?',
                        'Yes. The WeGo Star runs on weekday mornings and afternoons between Lebanon and Riverfront Station in downtown '
                        'Nashville.')],
               'sources': [('Metro Nashville: History of Metro', 'https://www.nashville.gov/departments/government/history-metro'),
                           ('Metro Parks: About Us', 'https://www.nashville.gov/departments/parks/about-us'),
                           ('Metro Nashville: Seven perfect parks',
                            'https://nashville.gov/departments/general-services/news/seven-perfect-parks'),
                           ('WeGo Public Transit: Buses', 'https://www.wegotransit.com/ride/transit-services/buses'),
                           ('WeGo Public Transit: WeGo Star', 'https://www.wegotransit.com/ride/transit-services/train/'),
                           ('Vanderbilt Level 1 Trauma Center', 'https://www.vumc.org/trauma-and-scc/trauma-0'),
                           ('Nashville Area Chamber: Colleges &amp; Universities',
                            'https://nashvillechamber.com/workforce-and-education/colleges-and-universities/')]},
 'memphis': {'intro': 'Memphis sits on a bluff above the Mississippi River and is the seat of Shelby County. It is known for Beale Street, '
                      'Graceland and its blues and soul history, and it is where FedEx was founded.',
             'areas': [('Downtown',
                        'The city&rsquo;s oldest section on the river bluffs, home to the Beale Street entertainment district, the '
                        'riverfront and FedExForum.'),
                       ('South Main', 'The South Main Historic Arts District, one of the districts that make up downtown Memphis.'),
                       ('Midtown',
                        'A mostly residential area known for arts and live music, with Crosstown Concourse, the Broad Avenue Arts District '
                        'and Overton Park.'),
                       ('Overton Square', 'A Midtown performing-arts district with theater companies and restaurants.'),
                       ('Cooper-Young',
                        'A historic district in Midtown, listed on the National Register of Historic Places, packed with homes, bars, '
                        'shops and galleries.'),
                       ('East Memphis',
                        'A busy shopping, dining and office corridor along Poplar Avenue on both sides of I-240, near Shelby Farms Park.'),
                       ('South Memphis',
                        'The heart of the city&rsquo;s soul and rock &rsquo;n&rsquo; roll heritage, with the Stax Museum of American Soul '
                        'Music and Graceland.')],
             'sections': [('Getting around',
                           ['Interstates 40 and 55 both cross the Mississippi River at Memphis, making the city a major east&ndash;west '
                            'and north&ndash;south crossroads.',
                            'The Memphis Area Transit Authority (MATA) runs fixed-route buses in Memphis and parts of Shelby County, plus '
                            'vintage rail trolleys and MATAplus paratransit.',
                            'MATA also runs on-demand zones, including Groove On-Demand, which covers Downtown, the Medical District and '
                            'nearby neighborhoods.',
                            'The city&rsquo;s commercial airport, long known as Memphis International, was renamed Frederick W. Smith '
                            'International Airport in honor of the FedEx founder; the new name became official in August 2026.']),
                          ('Where people work',
                           ['FedEx was founded in Memphis in 1973 and built its package-sorting World Hub at the airport, which the '
                            'airport authority says remains one of the busiest cargo airports in the world.',
                            'FedEx Logistics, a FedEx subsidiary, has its global headquarters in downtown Memphis.',
                            'AutoZone, the auto parts retailer, is headquartered in Memphis.',
                            'The city is also home to St. Jude Children&rsquo;s Research Hospital, the University of Tennessee Health '
                            'Science Center and the hospitals of the Medical District.']),
                          ('Parks and the outdoors',
                           ['Shelby Farms Park in eastern Memphis covers about 4,500 acres, with lakes for paddling, a bison herd, trails '
                            'and a large off-leash dog park.',
                            'The Shelby Farms Greenline gives cyclists and walkers more than 10 miles of paved path toward Midtown.',
                            'Overton Park in Midtown spans 342 acres and includes the 126-acre Old Forest State Natural Area, the Memphis '
                            'Zoo and the Overton Park Shell.',
                            'Tom Lee Park sits between downtown and the Mississippi River.']),
                          ('Schools, colleges and hospitals',
                           ['Memphis-Shelby County Schools serves the city and most unincorporated parts of the county, while Arlington, '
                            'Bartlett, Collierville, Germantown, Lakeland and Millington run their own districts.',
                            'Colleges include the University of Memphis, Rhodes College, Christian Brothers University, LeMoyne-Owen '
                            'College, Southwest Tennessee Community College and the University of Tennessee Health Science Center.',
                            'Regional One Health&rsquo;s Elvis Presley Trauma Center is a Level 1 trauma center and says it is the only '
                            'one within a 150-mile radius.',
                            'St. Jude Children&rsquo;s Research Hospital, founded by entertainer Danny Thomas, opened in Memphis in 1962 '
                            'to research and treat childhood catastrophic diseases.']),
                          ('Events and local life',
                           ['The Memphis in May International Festival, held since 1977, is best known for the World Championship Barbecue '
                            'Cooking Contest.',
                            'The Cooper-Young Festival fills the Midtown neighborhood on a Saturday each September with art, food and live '
                            'music.',
                            'Beale Street is a National Historic Landmark known for live music and dining.',
                            'Graceland, Elvis Presley&rsquo;s former home, and the Stax Museum of American Soul Music are both in South '
                            'Memphis.']),
                          ('Good to know before you move',
                           ['School districts follow municipal lines in Shelby County, so check which district serves an address in the '
                            'suburbs.',
                            'Memphis is a regional hub: Regional One&rsquo;s trauma center treats patients from Tennessee, Mississippi, '
                            'Arkansas and Missouri.',
                            'Planning a visit first? See our <a href="/blog/things-to-do-in-memphis/">things to do in Memphis '
                            'guide</a>.'])],
             'faq': [('Which school district serves Memphis?',
                      'Memphis-Shelby County Schools serves the city of Memphis and most unincorporated areas of Shelby County. Suburbs '
                      'such as Germantown, Collierville and Bartlett have their own districts.'),
                     ('What is Memphis in May?',
                      'It is the city&rsquo;s spring festival, held since 1977 and best known for the World Championship Barbecue Cooking '
                      'Contest.')],
             'sources': [('MATA: Inside MATA', 'https://www.matatransit.com/about/inside-mata/'),
                         ('Memphis International Airport: Airport History', 'https://www.flymemphis.com/Airport-History'),
                         ('Regional One Health: Elvis Presley Trauma Center',
                          'https://www.regionalonehealth.org/main-campus/regional-medical-center/elvis-presley-trauma-center/'),
                         ('Memphis in May: Our History', 'https://memphisinmay.org/about/history'),
                         ('Memphis Travel: Neighborhoods', 'https://www.memphistravel.com/neighborhoods'),
                         ('Memphis Travel: Shelby Farms Park',
                          'https://www.memphistravel.com/sports-outdoor-activites/shelby-farms-park-conservancy'),
                         ('Greater Memphis Chamber: Education', 'https://memphischamber.com/workforce-development/education/')]},
 'knoxville': {'intro': 'Knoxville is the seat of Knox County and was the first capital of Tennessee, settled in 1786 along the Tennessee '
                        'River in East Tennessee. It is home to the University of Tennessee&rsquo;s flagship campus, and U.S. 441 links '
                        'the city to Great Smoky Mountains National Park.',
               'areas': [('Downtown',
                          'The center of the city, built around Market Square between Wall and Union avenues, with World&rsquo;s Fair '
                          'Park, site of the 1982 World&rsquo;s Fair, nearby.'),
                         ('UT Campus &amp; Cumberland Avenue',
                          'The University of Tennessee area along Cumberland Avenue, known locally as The Strip, popular with students and '
                          'young adults.'),
                         ('South Knoxville',
                          'The area south of the Tennessee River, known as SoKno, home to the Urban Wilderness and Ijams Nature Center.'),
                         ('Old North Knoxville',
                          'A 324-acre historic district off Broadway between downtown and Sharp&rsquo;s Ridge, known for older homes, '
                          'murals and coffee shops.'),
                         ('Happy Holler',
                          'A small historic district along North Central Avenue about half a mile northwest of downtown, with a cinema, '
                          'vintage shops and casual food.'),
                         ('Fountain City',
                          'A community in north Knoxville, about six miles from downtown, with a city park and a local art center.'),
                         ('Bearden',
                          'A west-side area along Kingston Pike about five miles from downtown, with galleries, breweries and the historic '
                          'Westwood area.')],
               'sections': [('Getting around',
                             ['Interstates 40 and 75 both serve Knoxville and merge west of downtown, while I-640 offers a bypass and '
                              'I-275 links downtown to I-75 north.',
                              'Knoxville Area Transit (KAT) runs the city&rsquo;s public bus system, including a Downtown Connector route '
                              'and paratransit service.',
                              'McGhee Tyson Airport, run by the Metropolitan Knoxville Airport Authority, is in Alcoa about 12 miles south '
                              'of downtown.',
                              'U.S. 441 connects Knoxville to Great Smoky Mountains National Park.']),
                            ('Where people work',
                             ['The University of Tennessee, Knoxville, flagship of the UT System, and the University of Tennessee Medical '
                              'Center are both based in the city.',
                              'Pilot Company, founded in 1958, is headquartered in Knoxville.',
                              'Covenant Health, a regional hospital system, has its headquarters in Knoxville.']),
                            ('Parks and the outdoors',
                             ['Knoxville&rsquo;s Urban Wilderness has more than 60 miles of trails and greenways, plus lakes, quarries, '
                              'historic sites and a 600-acre wildlife area.',
                              'Ijams Nature Center and its quarries in South Knoxville are part of the Urban Wilderness.',
                              'World&rsquo;s Fair Park downtown was the site of the 1982 World&rsquo;s Fair; its Sunsphere has an '
                              'observation deck with views across the city.',
                              'The stretch of the Tennessee River through town is part of Fort Loudoun Lake.']),
                            ('Schools, colleges and hospitals',
                             ['Knox County Schools runs public schools in Knoxville, Farragut and the rest of the county; the separate '
                              'city and county systems merged for the 1987&ndash;1988 school year.',
                              'The University of Tennessee, Knoxville was founded in 1794 and is Tennessee&rsquo;s flagship land-grant '
                              'university.',
                              'The University of Tennessee Medical Center is a state-designated and American College of Surgeons-verified '
                              'Level I trauma center serving Knox County and 21 surrounding counties.',
                              'Fort Sanders Regional Medical Center, near downtown, is the flagship hospital of Covenant Health and dates '
                              'to 1920.']),
                            ('Events and local life',
                             ['Dogwood Arts celebrates spring each April, and its Dogwood Trails have guided drivers, cyclists and walkers '
                              'through blooming neighborhoods since 1955.',
                              'The Big Ears music festival is held each spring, in late March or early April.',
                              'Market Square hosts a farmers&rsquo; market most of the year (not in April) and the Concerts on the Square series '
                              'in summer.',
                              'Other yearly favorites include Brewers Jam in October and the Tennessee Valley Fair in September.']),
                            ('Good to know before you move',
                             ['The airport is in Alcoa, not Knoxville, so allow time for the drive south on Alcoa Highway.',
                              'Public schools are run by the county, so one district covers both city and county addresses.',
                              'South Knoxville&rsquo;s trail network is minutes from downtown, which makes outdoor time easy even without '
                              'leaving the city.',
                              'Planning a visit first? See our <a href="/blog/things-to-do-in-knoxville/">things to do in Knoxville '
                              'guide</a>.'])],
               'faq': [('Where is Knoxville&rsquo;s airport?',
                        'McGhee Tyson Airport is in Alcoa, about 12 miles south of downtown Knoxville, and is run by the Metropolitan '
                        'Knoxville Airport Authority.'),
                       ('Does Knoxville have its own school district?',
                        'No. Knox County Schools has served the city since the city and county systems merged for the 1987&ndash;1988 '
                        'school year.')],
               'sources': [('City of Knoxville: Knoxville Area Transit', 'https://www.knoxvilletn.gov/kat'),
                           ('City of Knoxville: Airports', 'https://knoxvilletn.gov/residents/streets_traffic_transit/airports'),
                           ('City of Knoxville: Urban Wilderness', 'https://knoxvilletn.gov/urbanwilderness'),
                           ('City of Knoxville: World&rsquo;s Fair Park',
                            'https://knoxvilletn.gov/government/city_departments_offices/parks_and_recreation/parks/world_s_fair_park'),
                           ('Visit Knoxville: Neighborhoods', 'https://www.visitknoxville.com/things-to-do/popular-spots/neighborhoods/'),
                           ('University of Tennessee Medical Center: Emergency &amp; Trauma Center',
                            'https://www.utmedical.org/centers-of-excellence/emergency-trauma-center'),
                           ('University of Tennessee, Knoxville: About UT', 'https://www.utk.edu/about')]},
 'chattanooga': {'intro': 'Chattanooga is the seat of Hamilton County, set along the Tennessee River right on the Georgia state line. With '
                          'Lookout Mountain rising above the city, it pairs a riverfront downtown with easy access to the outdoors.',
                 'areas': [('City Center',
                            'The heart of downtown, where much of the dining, shopping and startup scene is concentrated, including '
                            'Warehouse Row.'),
                           ('Southside',
                            'A district stretching between 12th and 20th streets, anchored by the historic Chattanooga Choo Choo, with '
                            'restaurants, galleries and nightlife.'),
                           ('Northshore',
                            'The area across the river from downtown, linked by several bridges including the pedestrian-only Walnut '
                            'Street Bridge, with Coolidge Park on the water.'),
                           ('Riverfront',
                            'The downtown waterfront around Ross&rsquo;s Landing, the center of the city&rsquo;s outdoor events.'),
                           ('Bluff View Art District', 'A small district of galleries and cafes overlooking the Tennessee River.'),
                           ('St. Elmo',
                            'A historic community at the base of Lookout Mountain, where the Incline Railway begins its climb.'),
                           ('MLK &amp; UTC',
                            'The area around the University of Tennessee at Chattanooga, known for a large 2016 mural by Meg Saligman '
                            'celebrating local cultural heritage.')],
                 'sections': [('Getting around',
                               ['The I-75 and I-24 interchange is a key link for freight, regional travel and daily commuting in and '
                                'around Chattanooga.',
                                'CARTA runs fixed-route buses across Chattanooga and Hamilton County, a downtown electric shuttle and '
                                'CARE-A-VAN service for riders with disabilities.',
                                'CARTA also operates the Lookout Mountain Incline Railway, which climbs from St. Elmo up the mountain.',
                                'Chattanooga Metropolitan Airport (CHA), first named Lovell Field, has been run by the Chattanooga '
                                'Metropolitan Airport Authority since 1985.',
                                'The Walnut Street Bridge is a pedestrian-only link between downtown and the Northshore.']),
                              ('Where people work',
                               ['Unum Group has its corporate headquarters in downtown Chattanooga.',
                                'Volkswagen has assembled vehicles at its Chattanooga plant since 2011.',
                                'EPB, the electric utility set up in 1935 as an independent board of the City of Chattanooga, also runs a '
                                'citywide fiber-optic network launched in 2009.']),
                              ('Parks and the outdoors',
                               ['The Tennessee Riverwalk follows the south bank of the river from Chickamauga Dam through downtown toward '
                                'St. Elmo, passing Ross&rsquo;s Landing and the Tennessee Aquarium.',
                                'Coolidge Park on the Northshore has a restored 1894 carousel, an interactive fountain, open lawns and '
                                'river access for kayaks and paddleboards.',
                                'Lookout Mountain rises above the city and is home to Ruby Falls, an underground waterfall attraction.',
                                'Signal Mountain, a mountaintop community about 20 minutes from downtown, is known for its trails.']),
                              ('Schools, colleges and hospitals',
                               ['Hamilton County Schools runs the public schools; the former Chattanooga City Schools district merged into '
                                'the county system in 1997.',
                                'The University of Tennessee at Chattanooga is a campus of the University of Tennessee System next to '
                                'downtown.',
                                'Chattanooga State Community College is the city&rsquo;s two-year community college.',
                                'Erlanger calls itself the region&rsquo;s only Level I trauma center and serves as the main resource for a '
                                '63-county area.']),
                              ('Events and local life',
                               ['The Chattanooga Market fills First Horizon Pavilion on Sundays from April through November with regional '
                                'produce, crafts, food and live music.',
                                'The Tennessee Aquarium stands on the riverfront by Ross&rsquo;s Landing.',
                                'Coolidge Park&rsquo;s lawns host outdoor concerts, and its Walker Pavilion is used for festivals and '
                                'events.']),
                              ('Good to know before you move',
                               ['The Georgia state line runs along the city&rsquo;s southern edge.',
                                'EPB supplies both electricity and fiber-optic internet service in its area.',
                                'The Tennessee River is held back by Chickamauga Dam just north of downtown.',
                                'Planning a visit first? See our <a href="/blog/things-to-do-in-chattanooga/">things to do in Chattanooga '
                                'guide</a>.'])],
                 'faq': [('Who runs public transit in Chattanooga?',
                          'CARTA, the Chattanooga Area Regional Transportation Authority, runs the buses, the downtown electric shuttle, '
                          'CARE-A-VAN service and the Lookout Mountain Incline Railway.'),
                         ('Which school district serves Chattanooga?',
                          'Hamilton County Schools. The old Chattanooga City Schools district merged into the county system in 1997.')],
                 'sources': [('CARTA: Who We Are', 'https://gocarta.org/about/who-we-are'),
                             ('City of Chattanooga: Coolidge Park', 'https://chattanooga.gov/things-to-do/parks/coolidge-park'),
                             ('City of Chattanooga: Tennessee Riverwalk',
                              'https://register.chattanooga.gov/things-to-do/greenways-trails/tennessee-riverwalk'),
                             ('Visit Chattanooga: Neighborhoods', 'https://visitchattanooga.com/plan/neighborhoods'),
                             ('Erlanger: Trauma', 'https://www.erlanger.org/trauma'),
                             ('Chattanooga Metropolitan Airport: History', 'https://www.flycha.com/history'),
                             ('EPB: History', 'https://epb.com/about/history/')]},
 'clarksville': {'intro': 'Clarksville was founded in 1784 where the Red River meets the Cumberland, and today it is the only incorporated '
                          'city in Montgomery County. Fort Campbell, home of the 101st Airborne Division (Air Assault), sits right next '
                          'door on the Kentucky line, so military families are a big part of daily life here.',
                 'areas': [('Historic Downtown',
                            'The old riverside core, home to the Roxy Theatre, the Customs House Museum and the restored L&amp;N train '
                            'station.'),
                           ('Austin Peay area',
                            'The Austin Peay State University campus sits beside downtown, giving the center of the city a college-town feel.'),
                           ('New Providence',
                            'A former separate town across the Red River from the old downtown that Clarksville annexed in the 1960s.'),
                           ('Saint Bethlehem',
                            'An older community taken into the city in the 1960s, with Interstate 24 built just to its north.'),
                           ('Sango',
                            'A community in southeastern Montgomery County near I-24 and U.S. 41A, parts of which have been annexed into '
                            'Clarksville; it has its own freestanding emergency room, Vanderbilt Emergency Sango.')],
                 'sections': [('Getting around',
                               ['Interstate 24 runs through the city and links Clarksville with Nashville, about 45 miles to the '
                                'southeast.',
                                'U.S. highways 41 and 79 also serve Montgomery County, along with a long list of state routes.',
                                'Clarksville Transit System (CTS) runs city buses from its transit center on Legion Street downtown, and '
                                'it also operates the Peay Pickup routes on the Austin Peay campus.',
                                'WeGo Route 94 runs weekday commuter buses between a park-and-ride lot at I-24 Exit 11 and downtown '
                                'Nashville.',
                                'Nashville International Airport is the nearest commercial airport, and Outlaw Field in Clarksville '
                                'handles general aviation.']),
                              ('Where people work',
                               ['Fort Campbell straddles the Tennessee&ndash;Kentucky line, with nearly two-thirds of its land in '
                                'Tennessee, and is home to the 101st Airborne Division (Air Assault).',
                                'The post also hosts the 5th Special Forces Group (Airborne) and the 160th Special Operations Aviation '
                                'Regiment (Airborne).',
                                'Manufacturing is a big part of the local economy, and Trane, Hankook Tire, LG Electronics, Jostens and '
                                'Bridgestone Metalpha are on the state&rsquo;s list of the county&rsquo;s top employers.',
                                'The Clarksville-Montgomery County School System, the city and county governments, Austin Peay and the '
                                'city&rsquo;s main hospital are also among the largest employers.']),
                              ('Parks and the outdoors',
                               ['Dunbar Cave State Park, about 1.5 miles northeast of downtown, protects a cave roughly eight miles long '
                                'and offers hiking trails, a small lake and guided cave tours.',
                                'McGregor Park and the Cumberland RiverWalk line the downtown riverfront, with a 2-mile promenade, a '
                                'playground, a picnic area and a concert area.',
                                'The Clarksville Greenway is a long paved trail for walking, running and biking.',
                                'Rotary Park and North Ford both have paved and unpaved trails, and Rotary Park is a local favorite for '
                                'wooded hikes.',
                                'Downtown&rsquo;s Upland Trail connects to the RiverWalk by a pedestrian overpass.']),
                              ('Schools, colleges and hospitals',
                               ['The Clarksville-Montgomery County School System (CMCSS) is the public school district for Clarksville and '
                                'Montgomery County.',
                                'Austin Peay State University, established in 1927 and named for Austin Peay, is the city&rsquo;s public '
                                'university.',
                                'Nashville State Community College has a Clarksville campus, and the Tennessee College of Applied '
                                'Technology (TCAT) Dickson runs a Clarksville campus in the Clarksville-Montgomery County Industrial Park.',
                                'Vanderbilt Clarksville Hospital, the former Tennova hospital, became part of Vanderbilt Health in '
                                'February 2026; it has 270 beds and a Level II neonatal intensive care unit.']),
                              ('Events and local life',
                               ['McGregor Park hosts Clarksville Riverfest and an Independence Day celebration on the river.',
                                'Downtown events include the First Thursday ArtWalk, Downtown @ Sundown and Christmas on the Cumberland.',
                                'The Montgomery County Fair, Oktoberfest, Artsville Fest and the Fort Defiance surrender reenactment are '
                                'also on the local calendar.']),
                              ('Good to know before you move',
                               ['Fort Campbell is about 10 miles from downtown, and most of its on-post housing is in Fort Campbell North, '
                                'across the state line in Christian County, Kentucky.',
                                'Montgomery County covers 544 square miles, and Clarksville is its only incorporated city.',
                                'Austin Peay students, faculty and staff can ride any CTS bus free with a valid Peay Pickup card and '
                                'university ID.',
                                'Severe weather is a real concern here: a deadly EF-3 tornado struck Clarksville on December 9, 2023, and '
                                'damaged hundreds of homes.'])],
                 'faq': [('How close is Clarksville to Fort Campbell?',
                          'Very close. Fort Campbell straddles the Tennessee&ndash;Kentucky line about 10 miles from downtown, and '
                          'Clarksville is the largest city next to the post.'),
                         ('How far is Clarksville from Nashville?',
                          'About 45 miles along I-24. WeGo Route 94 offers weekday commuter buses to downtown Nashville from a '
                          'park-and-ride lot at Exit 11.')],
                 'sources': [('Visit Clarksville community fact sheet', 'https://www.visitclarksvilletn.com/media/community-fact-sheet/'),
                             ('Montgomery County: Military, Veterans and Family Members', 'https://montgomerytn.gov/residents/military'),
                             ('Tennessee Department of Economic and Community Development: Montgomery County',
                              'https://tnecd.com/?p=10991'),
                             ('Tennessee State Parks: Dunbar Cave',
                              'https://tnstateparks.com/parks/dunbar-cave'),
                             ('Austin Peay State University: CTS bus service', 'https://www.apsu.edu/police/bus'),
                             ('WeGo Public Transit: Park &amp; Ride', 'https://www.wegotransit.com/ride/transit-services/park-ride'),
                             ('Vanderbilt Health: Vanderbilt Clarksville Hospital',
                              'https://news.vumc.org/2026/02/02/vanderbilt-health-acquires-tennovas-clarksville-hospital-and-related-physician-clinics-from-community-health-systems')]},
 'murfreesboro': {'intro': 'Murfreesboro is the county seat of Rutherford County, and a stone monument near Middle Tennessee State '
                           'University marks the geographic center of Tennessee. The university, the 1859 courthouse downtown and Stones '
                           'River National Battlefield all shape everyday life here.',
                  'areas': [('Downtown',
                             'The historic core around the 1859 Rutherford County Courthouse, with shops, older homes and the Lytle Creek '
                             'Trail.'),
                            ('Northwoods',
                             'A central neighborhood of roomy homes under mature trees, close to shopping, schools and McKnight Park.'),
                            ('Berkshire',
                             'A quiet suburban area in northwest Murfreesboro with large yards and the Cason Trailhead nearby.'),
                            ('Blackman',
                             'A large, quiet west-side area of tree-lined streets and newer homes, in a historic community more than 200 '
                             'years old.'),
                            ('Indian Hills', 'Established brick homes in south Murfreesboro built around the Indian Hills Golf Club.'),
                            ('MTSU campus area',
                             'Middle Tennessee State University covers more than 500 acres, and the geographic-center monument stands '
                             'about half a mile north of campus on Old Lascassas Pike.')],
                  'sections': [('Getting around',
                                ['Interstate 24 is Rutherford County&rsquo;s interstate, and U.S. 31, 41, 70 and 231 also pass through the '
                                 'county.',
                                 'Murfreesboro Transit, the city bus system that launched as Rover in 2007, runs seven routes that all '
                                 'start and transfer at the transit center at Walnut and Burton.',
                                 'WeGo Route 84 (Murfreesboro) serves a park-and-ride lot at 725 Bridge Avenue with free parking for '
                                 'riders and carpoolers.',
                                 'Nashville International Airport is the nearest commercial airport, about 33 miles from the county seat, '
                                 'and Smyrna has a general aviation airport.']),
                               ('Where people work',
                                ['Rutherford County Schools, Amazon, Middle Tennessee State University, the City of Murfreesboro and '
                                 'Ascension Saint Thomas Rutherford are among the largest employers based in Murfreesboro.',
                                 'Murfreesboro City Schools and the VA&rsquo;s Alvin C. York campus are also major local employers.',
                                 'Nissan&rsquo;s operation in nearby Smyrna is the county&rsquo;s largest employer, and Schneider Electric '
                                 'also has a large Smyrna workforce.',
                                 'Ingram Book Group in La Vergne rounds out the state&rsquo;s list of the county&rsquo;s top employers.']),
                               ('Parks and the outdoors',
                                ['Stones River National Battlefield, on Old Nashville Highway, preserves the site of a three-day battle in '
                                 'the winter of 1862&ndash;63 that involved about 81,000 Union and Confederate troops, and its trails '
                                 'double as city greenspace.',
                                 'The Murfreesboro Greenway System includes about ten miles of riverside trails along the Stones River, '
                                 'with links to battlefield sites and Fortress Rosecrans.',
                                 'Barfield Crescent Park on Veterans Parkway has hiking trails, a playground, a disc golf area and a '
                                 'wilderness station with classrooms and a backcountry campground.',
                                 'Cannonsburgh Village is a reconstructed Southern village with a gristmill, a one-room schoolhouse and a '
                                 'working blacksmith shop.']),
                               ('Schools, colleges and hospitals',
                                ['Murfreesboro City Schools runs 13 schools for pre-kindergarten through sixth grade.',
                                 'Because the city system stops at sixth grade, public middle and high school students attend Rutherford '
                                 'County Schools.',
                                 'Middle Tennessee State University opened in 1911 as Middle Tennessee State Normal School and now covers '
                                 'more than 500 acres.',
                                 'Ascension Saint Thomas Rutherford is a hospital and ER with heart and vascular care, and it is certified '
                                 'as a thrombectomy-capable stroke center.']),
                               ('Events and local life',
                                ['Uncle Dave Macon Days, a three-day old-time and Americana music festival each July, honors an early '
                                 'Grand Ole Opry star and includes music and dance competitions.',
                                 'The 1859 Rutherford County Courthouse is still a working county building, and the historic downtown '
                                 'district surrounds it.',
                                 'Downtown hosts community events such as Friday Night Live.',
                                 'Murfreesboro was first called Cannonsburgh, and it served as Tennessee&rsquo;s capital from 1818 to '
                                 '1826.']),
                               ('Good to know before you move',
                                ['Commuters to Nashville can park free at the WeGo park-and-ride lot on Bridge Avenue.',
                                 'Nearby communities such as Christiana, Rockvale and Walterhill sit outside Murfreesboro proper and feel '
                                 'more rural.',
                                 'Veterans can get primary and specialty care at the VA&rsquo;s Alvin C. York campus on Lebanon Pike.'])],
                  'faq': [('Was Murfreesboro ever the state capital?',
                           'Yes. Murfreesboro served as Tennessee&rsquo;s capital from 1818 until 1826, when Nashville took over.'),
                          ('Is there public transit in Murfreesboro?',
                           'Yes. Murfreesboro Transit runs seven city bus routes from its transit center at Walnut and Burton, and WeGo '
                           'Route 84 serves a park-and-ride lot on Bridge Avenue.')],
                  'sources': [('Tennessee Department of Economic and Community Development: Rutherford County',
                               'https://tnecd.com/counties/rutherford'),
                              ('City of Murfreesboro: Public Transit',
                               'https://www.murfreesborotn.gov/248/Public-Transit---Rover-Bus-System'),
                              ('National Park Service: Murfreesboro Greenway System',
                               'https://www.nps.gov/stri/planyourvisit/greenway.htm'),
                              ('Middle Tennessee State University: A Brief History', 'https://www.mtsu.edu/about/history/'),
                              ('Murfreesboro City Schools', 'https://www.cityschools.net/schools'),
                              ('Ascension Saint Thomas Rutherford',
                               'https://healthcare.ascension.org/en/locations/tennessee/tnnas/murfreesboro-ascension-saint-thomas-rutherford'),
                              ('Livability: Murfreesboro neighborhoods', 'https://livability.com/tn/murfreesboro/neighborhoods/')]},
 'franklin': {'intro': 'Franklin is the county seat of Williamson County, set along the Harpeth River about 21 miles south of Nashville. '
                       'Its preserved Main Street and Civil War sites sit alongside the busy commercial area of Cool Springs.',
              'areas': [('Historic Downtown Franklin',
                         'Main Street and the blocks around it, with preserved Victorian-era homes, brick sidewalks and newer infill such '
                         'as Harpeth Square.'),
                        ('Cool Springs',
                         'Franklin&rsquo;s main commercial hub, with mostly modern apartments and condos close to the CoolSprings Galleria '
                         'mall.'),
                        ('Westhaven',
                         'A master-planned community designed for walking, with its own town center, on-site schools and a private golf '
                         'club.'),
                        ('Fieldstone Farms',
                         'One of Franklin&rsquo;s larger established neighborhoods, with a community center, pools, tennis courts and '
                         'trails along the Harpeth River.'),
                        ('McKay&rsquo;s Mill',
                         'A large planned community with a clubhouse and walking trails, with easy access to I-65 and Cool Springs.'),
                        ('Berry Farms',
                         'A New Urbanist community at Franklin&rsquo;s southern gateway, with a town center of shops, restaurants and a '
                         'grocery store.')],
              'sections': [('Getting around',
                            ['Interstate 65 runs through the eastern part of the city, and U.S. 31 and U.S. 431 meet in Franklin.',
                             'Franklin Transit Authority provides fixed-route buses and curb-to-curb Transit On Demand service, managed by '
                             'the TMA Group.',
                             'WeGo Route 95 (Spring Hill&ndash;Franklin) serves a free park-and-ride lot at the Williamson County Ag Expo '
                             'Park on Long Lane.',
                             'Nashville International Airport is the nearest commercial airport, about 24 miles from the county seat.']),
                           ('Where people work',
                            ['Community Health Systems, Nissan North America, Lee Company and Schneider Electric are among the largest '
                             'employers in Franklin, according to the state.',
                             'Williamson County Schools, Williamson County Government and Williamson Health are also major employers in '
                             'Franklin.',
                             'Tractor Supply Company, Lifeway Christian Resources and Comdata are major employers in neighboring '
                             'Brentwood.']),
                           ('Parks and the outdoors',
                            ['The Park at Harlinsdale Farm is a 200-acre former Tennessee Walking Horse farm with walking trails, a 4-acre '
                             'dog park and a catch-and-release pond.',
                             'Pinkerton Park covers 34 acres along the Harpeth River, with a one-mile paved loop and a pedestrian bridge '
                             'to downtown.',
                             'Fort Granger, a Union earthwork that served as a command post during the Battle of Franklin, has walking '
                             'trails and interpretive signs.',
                             'Eastern Flank Battle Park, next to Carnton, offers walks on reclaimed battlefield land protected by a '
                             'conservation easement.']),
                           ('Schools, colleges and hospitals',
                            ['Franklin Special School District (FSSD) runs eight schools for pre-kindergarten through eighth grade.',
                             'After eighth grade, FSSD students move into Williamson County Schools high schools, most often Franklin High '
                             'and Centennial High.',
                             'Columbia State Community College has its Williamson Campus on Liberty Pike in Franklin.',
                             'Williamson Medical Center, operated by Williamson Health, is the hospital on Carothers Parkway.']),
                           ('Events and local life',
                            ['The city&rsquo;s annual calendar includes the Main Street Festival in April, Pumpkinfest in October and '
                             'Dickens of a Christmas in December.',
                             'Franklin on the Fourth, sponsored by the Franklin Lions Club, and Bluegrass Along the Harpeth both take '
                             'place in July.',
                             'The Battle of Franklin Trust manages the Carter House and Carnton, two historic sites tied to the battle of '
                             'November 30, 1864.']),
                           ('Good to know before you move',
                            ['Franklin was founded in 1799 and named after Benjamin Franklin.',
                             'The city grew up on both sides of the Harpeth River, and several parks and neighborhoods sit along the '
                             'water.',
                             'FSSD covers most of Franklin but not all of it, so check the school zoning map for any address you are '
                             'considering.'])],
              'faq': [('How far is Franklin from Nashville?',
                       'About 21 miles south. I-65 runs through the east side of Franklin, and WeGo Route 95 serves a park-and-ride lot at '
                       'the Ag Expo Park on Long Lane.'),
                      ('Which school district serves Franklin?',
                       'Most of the city is in Franklin Special School District for pre-K through eighth grade, and those students then go '
                       'on to Williamson County Schools high schools. Areas outside the FSSD boundary are served by Williamson County '
                       'Schools.')],
              'sources': [('Tennessee Department of Economic and Community Development: Williamson County',
                           'https://tnecd.com/counties/williamson'),
                          ('City of Franklin: Franklin Transit Authority',
                           'https://www.franklintn.gov/government/board-of-mayor-aldermen/boards-and-commissions/franklin-transit-authority'),
                          ('City of Franklin: Historic Parks',
                           'https://www.franklintn.gov/government/departments-k-z/parks/historic-parks-audio-tour/historic-parks'),
                          ('Visit Franklin: The Park at Harlinsdale Farm',
                           'https://visitfranklin.com/see-and-do/the-park-at-harlinsdale-farm'),
                          ('Franklin Special School District: FAQ', 'https://www.fssd.org/faq'),
                          ('City of Franklin: Annual Events &amp; Festivals',
                           'https://www.franklintn.gov/government/departments-a-j/communications/public-outreach-special-events/annual-events-festivals'),
                          ('Livability: Franklin neighborhoods', 'https://livability.com/tn/franklin/neighborhoods/')]},
 'johnson-city': {'intro': 'Johnson City sits in the northeast corner of Tennessee, mostly in Washington County, with some outer areas '
                           'reaching into Carter and Sullivan counties. Together with Kingsport and Bristol it makes up the Tri-Cities, '
                           'and it is home to East Tennessee State University.',
                  'areas': [('Downtown',
                             'The historic center, home to the 5-acre Founders Park and the free Blue Plum Festival each June.'),
                            ('Tree Streets',
                             'A National Register historic district of Craftsman, Queen Anne and Colonial Revival homes, roughly bounded '
                             'by South Roan Street, West Chestnut Street and University Parkway.'),
                            ('ETSU area',
                             'The neighborhoods around East Tennessee State University&rsquo;s main campus, where Johnson City Transit '
                             'runs the BucShot shuttle for students and staff.'),
                            ('Mountain Home',
                             'A historic veterans campus established in 1901, now home to the Mountain Home VA Medical Center and a '
                             'national cemetery.'),
                            ('Buffalo Mountain',
                             'The south side of town rises to Buffalo Mountain Park, a city park with 8.2 miles of hiking trails.'),
                            ('Bristol Highway and Boone Lake',
                             'Winged Deer Park sits on Bristol Highway, and an arm of Boone Lake, a TVA reservoir, lies partly within city '
                             'limits.')],
                  'sections': [('Getting around',
                                ['Interstate 26 runs through Johnson City&rsquo;s business district and meets I-81 near Kingsport.',
                                 'Johnson City Transit (JCT), based on West Market Street, runs local bus routes and the BucShot shuttle '
                                 'around ETSU.',
                                 'ETSU students, faculty and staff ride the BucShot shuttle free by showing a university ID.',
                                 'Tri-Cities Regional Airport is the nearest commercial airport.',
                                 'The Tweetsie Trail, about 10 miles long, links Johnson City and Elizabethton for walkers and cyclists.']),
                               ('Where people work',
                                ['East Tennessee State University, Citigroup, Advanced Call Center Technologies and Johnson City Medical '
                                 'Center are among the largest employers in Johnson City, according to the state.',
                                 'The VA&rsquo;s Mountain Home campus is one of the biggest employers in Washington County.',
                                 'American Water Heater Company, State of Franklin Healthcare Associates, Johnson City Schools and the '
                                 'City of Johnson City are also on the state&rsquo;s list of top county employers.']),
                               ('Parks and the outdoors',
                                ['Buffalo Mountain Park has 8.2 miles of hiking trails, including the 4.5-mile White Rock loop, with a '
                                 '1,500-foot climb from the picnic area to the top.',
                                 'The Tweetsie Trail follows the old East Tennessee and Western North Carolina railroad bed and is '
                                 'relatively flat, which makes it popular for walking, running and biking.',
                                 'Winged Deer Park has 1.5 miles of paved, lighted trails, a half-mile track and mountain bike trails near '
                                 'its disc golf course.',
                                 'Tannery Knobs Mountain Bike Park covers more than 40 wooded acres less than a mile from the Tweetsie '
                                 'Trail.',
                                 'Founders Park downtown opened in 2014 as part of a stormwater project and has an amphitheater, walking '
                                 'paths and a creek.']),
                               ('Schools, colleges and hospitals',
                                ['Johnson City Schools runs 11 schools from pre-K through 12th grade, with Science Hill High School for '
                                 'grades 9&ndash;12.',
                                 'Washington County Schools, based in Jonesborough, is a separate district.',
                                 'East Tennessee State University was founded in 1911 as East Tennessee State Normal School and includes '
                                 'the Quillen College of Medicine and the Gatton College of Pharmacy.',
                                 'Johnson City Medical Center, part of Ballad Health, is a Level 1 trauma center.',
                                 'The Mountain Home VA Medical Center serves veterans and is affiliated with ETSU&rsquo;s Quillen College '
                                 'of Medicine.']),
                               ('Events and local life',
                                ['The Blue Plum Festival brings free music, art and food to closed-off downtown streets over the first '
                                 'weekend in June.',
                                 'The free Umoja Unity Festival celebrates different cultural traditions in downtown Johnson City.',
                                 'Founders Park&rsquo;s amphitheater, great lawn and pavilion can be rented for community events.']),
                               ('Good to know before you move',
                                ['Because the city reaches into three counties, check whether a home is in Washington, Carter or Sullivan '
                                 'County.',
                                 'Johnson City began in 1856 as a railroad stop called Johnson&rsquo;s Depot and was incorporated in 1869.',
                                 'The city lies just west of the Blue Ridge Mountains, close to the Virginia and North Carolina lines.',
                                 'The Mountain Home National Cemetery sits at the north end of the VA campus and has a visitor center.'])],
                  'faq': [('What county is Johnson City in?',
                           'Mostly Washington County, though some outer parts of the city extend into Carter and Sullivan counties.'),
                          ('What are the Tri-Cities?',
                           'Johnson City, Kingsport and Bristol are known together as the Tri-Cities. Tri-Cities Regional Airport is the '
                           'nearest commercial airport to Johnson City.')],
                  'sources': [('ETSU: Getting to know the area',
                               'https://www.etsu.edu/gradschool/orientation/getting-to-know-the-area.php'),
                              ('Ballad Health: Johnson City Medical Center',
                               'https://www.balladhealth.org/locations/hospitals/johnson-city-medical-center'),
                              ('Tennessee Department of Economic and Community Development: Washington County',
                               'https://tnecd.com/counties/washington'),
                              ('City of Johnson City: Hiking and biking trails',
                               'https://www.johnsoncitytn.org/business_detail_T5_R11.php'),
                              ('Johnson City Schools: About', 'https://www.jcschools.org/about'),
                              ('ETSU: BucShot', 'https://www.etsu.edu/facilities/parking/bucshot.php'),
                              ('Blue Plum Organization', 'https://www.blueplum.org/')]},
 'jackson': {'intro': 'Jackson is the county seat of Madison County and a West Tennessee hub between Memphis and Nashville, with '
                      'Interstate 40 running right through town. It mixes a historic downtown, several colleges and a large regional '
                      'hospital with a strong base of manufacturing jobs.',
             'areas': [('Downtown and the Arts District',
                        'The historic core around Main Street, where the City Council approved a designated Arts District in 2022 that '
                        'takes in The Ned, the Carnegie Center and a growing set of murals.'),
                       ('Bemis',
                        'A former cotton-mill company town south of the center, built from 1900 and annexed by Jackson in 1977, with a '
                        'large National Register historic district.'),
                       ('North Jackson', 'The area along the US 45 Bypass where Union University moved its main campus in 1975.'),
                       ('North Parkway', 'The corridor where Jackson State Community College has its campus.'),
                       ('Casey Jones Village area',
                        'The stretch by I-40 where the Casey Jones home and railroad museum sit beside the Old Country Store, a common '
                        'stop for travelers.'),
                       ('South Highland Avenue',
                        'US 45 heading south from downtown, where the city-run Jackson Fairgrounds sits about a mile from the center.')],
             'sections': [('Getting around',
                           ['Interstate 40 crosses Jackson east to west with several exits, and US 45 runs north to south through the city '
                            'as Highland Avenue.',
                            'The US 45 Bypass, also called the Keith Short Bypass on the west side, carries traffic around the north and '
                            'west sides of town.',
                            'The Jackson Transit Authority runs fixed-route city buses plus The Lift, a service for riders who can&rsquo;t '
                            'use the regular buses because of a disability.',
                            'Jackson Regional Airport, known as McKellar&ndash;Sipes Regional Airport until it was renamed in December '
                            '2024, is the city&rsquo;s airport.']),
                          ('Where people work',
                           ['The state economic development agency lists Jackson-Madison County General Hospital as the county&rsquo;s top '
                            'employer, followed by the Jackson-Madison County School System.',
                            'Manufacturing is a big part of the local economy, with Pringles, Delta Faucet, Stanley Black and Decker and '
                            'Toyota Boshoku Tennessee among the largest employers on the state&rsquo;s list.',
                            'The City of Jackson and Madison County government are also among the area&rsquo;s major employers.',
                            'Freight railroads serving the county include CSX, Norfolk Southern and the West Tennessee Railroad.']),
                          ('Parks and the outdoors',
                           ['The city says it runs 20 public parks, two public swimming pools and one public golf course, along with the '
                            'Jackson Sportsplex for organized sports.',
                            'Cypress Grove Nature Park covers about 165 acres and has a boardwalk of roughly 1.35 miles, plus a raptor '
                            'center for birds of prey that can&rsquo;t be released.',
                            'Cypress Grove is part of the Jackson Greenbelt and opened in the mid-1980s, with an observation tower over '
                            'its lake.',
                            'Pinson Mounds State Archaeological Park, about 9 miles southeast of Jackson, protects the largest earthen '
                            'mound complex in Tennessee, including the 72-foot Sauls Mound.',
                            'The Jackson Fairgrounds park on South Highland Avenue includes public fishing lakes along with its grandstand '
                            'and track.']),
                          ('Schools, colleges and hospitals',
                           ['Public schools are run by the Jackson-Madison County School System, which serves both the city and the rest '
                            'of Madison County.',
                            'Union University, affiliated with the Tennessee Baptist Convention, traces its roots to 1823 and has its main '
                            'campus in north Jackson.',
                            'Lane College is a historically Black college founded in 1882 by Bishop Isaac Lane and tied to the Christian '
                            'Methodist Episcopal Church.',
                            'Jackson State Community College opened in 1967 as one of Tennessee&rsquo;s first three community colleges, '
                            'and the University of Memphis has held classes at its Lambuth campus in Jackson since 2011.',
                            'Jackson-Madison County General Hospital, part of West Tennessee Healthcare, runs a 24-hour emergency '
                            'department on Skyline Drive.']),
                          ('Events and local life',
                           ['The Jackson Fairgrounds hosts the West Tennessee State Fair each year, along with the AKC Hub City All Breed '
                            'Dog Show, concerts and consumer shows.',
                            'Casey Jones Village celebrates the famous railroad engineer with his home and a railroad museum next door, '
                            'plus the Old Country Store restaurant.',
                            'The Ned, the Carnegie Center and the Carl Perkins Civic Center are city venues for shows, exhibits and '
                            'community events.',
                            'The Jackson Rockabillys play Prospect League baseball at the city&rsquo;s ballpark.']),
                          ('Good to know before you move',
                           ['Jackson Energy Authority, a public utility, provides electricity, natural gas, propane, water and wastewater '
                            'service in Jackson and offers internet and TV through EPlus Broadband.',
                            'Madison County is in the Central Time Zone.',
                            'Jackson was founded in 1821 as Alexandria and renamed for Andrew Jackson in 1822.',
                            'City and county share one school system, so you won&rsquo;t need to sort out separate city and county '
                            'districts when choosing a home.'])],
             'faq': [('Does Jackson, Tennessee have public transit?',
                      'Yes. The Jackson Transit Authority runs fixed-route buses around the city and The Lift for riders whose disability '
                      'keeps them from using the regular routes.'),
                     ('What colleges are in Jackson?',
                      'Jackson is home to Union University, Lane College, Jackson State Community College and the University of Memphis '
                      'Lambuth campus.')],
             'sources': [('City of Jackson Recreation &amp; Parks', 'https://www.jacksontn.gov/government/departments/recreation_parks'),
                         ('City of Jackson: Cypress Grove Nature Park 40th anniversary',
                          'https://engineering.jacksontn.gov/government/communications/public_notices___press_releases/cypressgrove40thanniversary'),
                         ('City of Jackson: Jackson Fairgrounds', 'https://jacksontn.gov/residents/arts_entertainment/jackson_fairgrounds'),
                         ('Tennessee Department of Economic and Community Development: Madison County',
                          'https://tnecd.com/counties/madison/'),
                         ('Jackson Regional Airport history', 'https://www.flyjackson.com/history'),
                         ('TDEC: Pinson Mounds State Archaeological Park',
                          'https://www.tn.gov/environment/program-areas/archaeology/arch-parks/pinson-mounds.html'),
                         ('Jackson Energy Authority: Our Story', 'https://www.jaxenergy.com/about-us/our-story')]},
 'hendersonville': {'intro': 'Hendersonville is a lakeside city in southwestern Sumner County, about 18 miles northeast of downtown '
                             'Nashville, with more than 26 miles of shoreline on Old Hickory Lake. It became a city in 1969 and today '
                             'pairs lake parks and suburban neighborhoods with history that reaches back to the 1780s.',
                    'areas': [('Indian Lake area',
                               'The Indian Lake Boulevard area, home to the Streets of Indian Lake shopping district and Union '
                               'University&rsquo;s Hendersonville campus, with Rock Castle nearby off Indian Lake Road.'),
                              ('Drakes Creek and East Main Street',
                               'The stretch along East Main Street with Drakes Creek Park and Memorial Park.'),
                              ('Sanders Ferry',
                               'A lakeside part of town around Sanders Ferry Park and Veterans Park, with a boat launch, disc golf and '
                               'playgrounds.'),
                              ('Saundersville Road', 'The road that is home to the city-owned Country Hills Golf Course.'),
                              ('New Shackle Island Road',
                               'State Route 258 running north from the center, where TriStar Hendersonville Medical Center sits.'),
                              ('Long Hollow Pike', 'The corridor where Beech Senior High School is located.')],
                    'sections': [('Getting around',
                                  ['The main roads are US 31E (Gallatin Pike), Vietnam Veterans Boulevard (State Route 386) and New '
                                   'Shackle Island Road (State Route 258).',
                                   'Downtown Nashville is under 20 miles away, and Nashville International Airport is about 20 miles from '
                                   'the city.',
                                   'WeGo Public Transit&rsquo;s route 87 Gallatin/Hendersonville runs weekday commuter buses between '
                                   'Sumner County and downtown Nashville, with no weekend or holiday service.',
                                   'Interstate 65 is about 5 miles away, and Sumner County Regional Airport serves small planes about 14 '
                                   'miles from town.']),
                                 ('Where people work',
                                  ['Health care is anchored by TriStar Hendersonville Medical Center, which has served the area for more '
                                   'than 40 years.',
                                   'The Middle Tennessee Industrial Development Association&rsquo;s Hendersonville profile lists '
                                   'manufacturers such as MGM Industries, Nashville Tempered Glass and ITW Dynatec.',
                                   'With downtown Nashville under 20 miles away, jobs across the Nashville area are within commuting '
                                   'distance.']),
                                 ('Parks and the outdoors',
                                  ['Old Hickory Lake is managed by the US Army Corps of Engineers and is known for boating, fishing and '
                                   'largemouth bass.',
                                   'Sanders Ferry Park has a boat launch, an accessible fishing pier, an 18-hole disc golf course and a '
                                   'model airplane field.',
                                   'Memorial Park on East Main Street has a dog park, tennis courts, trails and picnic shelters, and '
                                   'Drakes Creek Park nearby has a large athletic complex.',
                                   'Veterans Park offers a pickleball complex and Mary&rsquo;s Magical Place, an inclusive playground.',
                                   'The city also owns Country Hills Golf Course, an 18-hole course on Saundersville Road.']),
                                 ('Schools, colleges and hospitals',
                                  ['Public schools are run by Sumner County Schools, which operates Hendersonville High School and Beech '
                                   'Senior High School in the city.',
                                   'Merrol Hyde Magnet School, a Sumner County magnet school, is also in Hendersonville.',
                                   'Union University&rsquo;s Hendersonville campus on Indian Lake Boulevard offers accelerated degrees for '
                                   'adult learners, including an accelerated nursing program, and Volunteer State Community College is '
                                   'nearby in Gallatin.',
                                   'TriStar Hendersonville Medical Center has an emergency room, a certified primary stroke center and '
                                   'what it describes as Sumner County&rsquo;s only neonatal intensive care unit.']),
                                 ('Events and local life',
                                  ['City Parks and Recreation hosts yearly events including the Freedom Festival, Hendersonville Pig Fest, '
                                   'Sumner Fest and a Veterans Day Parade.',
                                   'Holiday traditions include a Christmas parade, a Christmas tree lighting, a Festival of Lights and a '
                                   'Christmas boat parade on the lake.',
                                   'Trick or Treat at Drakes Creek brings families to the park each fall.',
                                   'Rock Castle State Historic Site, the stone home Daniel Smith began building in 1784, is preserved on '
                                   'the shore of Old Hickory Lake.']),
                                 ('Good to know before you move',
                                  ['Hendersonville was incorporated in 1969, so it is a young city even though settlement here dates to '
                                   'the 1780s.',
                                   'Old Hickory Lake is a US Army Corps of Engineers lake, so the shoreline and its recreation areas are '
                                   'federally managed.',
                                   'Hendersonville is served by the county school district, so school zoning comes from Sumner County '
                                   'Schools rather than the city.'])],
                    'faq': [('How far is Hendersonville from Nashville?',
                             'Hendersonville is about 18 miles northeast of downtown Nashville and roughly 20 miles from Nashville '
                             'International Airport.'),
                            ('Is there a hospital in Hendersonville?',
                             'Yes. TriStar Hendersonville Medical Center on New Shackle Island Road has an emergency room, a primary '
                             'stroke center and a neonatal intensive care unit.')],
                    'sources': [('City of Hendersonville: City History', 'https://hvilletn.org/370/City-History'),
                                ('City of Hendersonville: Demographics', 'https://hvilletn.org/233/Demographics'),
                                ('City of Hendersonville: Special Events', 'https://hvilletn.org/253/Special-Events-and-Tournaments'),
                                ('City of Hendersonville: Sanders Ferry Park facility',
                                 'https://hvilletn.org/Facilities/Facility/Details/-30'),
                                ('MTIDA Hendersonville community data profile 2026',
                                 'https://www.mtida.org/images/uploads/county_files/Hendersonville_Sumner_County_2026.pdf'),
                                ('Tennessee Historical Commission: Rock Castle',
                                 'https://www.tn.gov/historicalcommission/state-programs/state-historic-sites/rock-castle.html'),
                                ('TriStar Hendersonville Medical Center',
                                 'https://tristarhealth.com/locations/tristar-hendersonville/about')]},
 'smyrna': {'intro': 'Smyrna is a town in Rutherford County, southeast of Nashville, best known as the home of Nissan&rsquo;s first US '
                     'assembly plant. It pairs a historic Depot District with a long greenway, a general aviation airport on a former Air '
                     'Force base and plenty of parks.',
            'areas': [('Depot District',
                       'The historic downtown around Front Street and the train depot, where many of the town&rsquo;s festivals and the '
                       'Christmas tree lighting take place.'),
                      ('Sam Ridley Parkway',
                       'The road that is home to Lee Victory Recreation Park and the Smyrna Outdoor Adventure Center.'),
                      ('Hilltop-Rosenwald',
                       'The area around Mason Tucker Drive with Hilltop-Rosenwald Park and the Rosenwald Community Center.'),
                      ('Enon Springs Road', 'A residential stretch with Gregory Mill Park and J.J. McWilliams Old Rock School Park.'),
                      ('Stewarts Creek', 'The area around Stewarts Creek High School, with a boat ramp and trail on the creek.'),
                      ('Sewart and the airport',
                       'The area around the former Sewart Air Force Base, now Smyrna Airport, with a greenway trailhead named for the old '
                       'base.')],
            'sections': [('Getting around',
                          ['Interstate 24 is about 3 miles from town and I-840 about 7 miles, with US 41 and US 70 running through the '
                           'area.',
                           'Nashville International Airport is about 15 miles away for airline travel.',
                           'Smyrna Airport is a general aviation and reliever airport for Nashville, with a main runway of more than 8,000 '
                           'feet.',
                           'WeGo Public Transit&rsquo;s route 86 Smyrna/La Vergne runs weekday commuter buses to downtown Nashville, with '
                           'no weekend or holiday service.']),
                         ('Where people work',
                          ['Nissan&rsquo;s Smyrna Vehicle Assembly Plant started production on June 16, 1983, building the first Nissan '
                           'made in the United States, and Nissan North America tops the list of major employers in the '
                           'Smyrna&ndash;Rutherford County data profile.',
                           'Vi-Jon makes personal care products such as mouthwash, soap and hand sanitizer at its plant in Smyrna.',
                           'Schneider Electric runs a manufacturing site in Smyrna that the state counts among its Tennessee facilities.']),
                         ('Parks and the outdoors',
                          ['The town greenway links Lee Victory Recreation Park, Rotary Soccer Park, Volunteer Park and Sharp Springs '
                           'Natural Area, with trailheads spread across Smyrna.',
                           'Stewart Creek Boat Ramp and Trail sits at the far end of the greenway for paddlers and anglers.',
                           'Lee Victory Recreation Park hosts many town celebrations and holds the Captain Jeff Kuss USMC Memorial.',
                           'Smyrna&rsquo;s parks include Bark Springs Park, Gregory Mill Park and the Todd Lane Baseball Complex, plus the '
                           'Smyrna Outdoor Adventure Center and a town golf course.']),
                         ('Schools, colleges and hospitals',
                          ['Public schools are run by Rutherford County Schools, the countywide district.',
                           'The town has two public high schools, Smyrna High School and Stewarts Creek High School.',
                           'TriStar StoneCrest Medical Center on Stonecrest Boulevard has served Rutherford County since 2003 and offers '
                           'emergency care, obstetrics, surgery and cancer care.']),
                         ('Events and local life',
                          ['Smyrna Depot Days, the Depot District BBQ Festival and a car show bring crowds downtown each year.',
                           'Lee Victory Recreation Park hosts the town&rsquo;s Independence Day celebration with fireworks, plus Memorial '
                           'Day and Veterans Day ceremonies at the Kuss Memorial.',
                           'Fall brings Halloween in the Park at Sharp Springs Park and Fright Nights at the Smyrna Outdoor Adventure '
                           'Center.',
                           'The Sam Davis Home and Museum, a 168-acre historic farm run by a nonprofit association, is one of the '
                           'town&rsquo;s landmarks.']),
                         ('Good to know before you move',
                          ['Smyrna is legally a town, first incorporated in 1869 and again in 1915, and it moved to a city manager form of '
                           'government with a new charter in 2000.',
                           'The airport began as an Army air field in 1942 and was Sewart Air Force Base until 1970; today the town and '
                           'Rutherford County share ownership.',
                           'Rutherford County Schools draws attendance zones, so check which high school serves an address before you buy.',
                           'Town Hall is on South Lowry Street, which is also the route of the annual Christmas Parade.'])],
            'faq': [('Is Smyrna a city or a town?',
                     'Smyrna is officially a town. It first incorporated in 1869, incorporated again in 1915 and adopted its current '
                     'charter in 2000.'),
                    ('What is Smyrna, Tennessee known for?',
                     'Smyrna is best known for Nissan&rsquo;s assembly plant, which built the first US-made Nissan in 1983, and for the '
                     'Sam Davis Home historic site.')],
            'sources': [('Town of Smyrna: Live in Smyrna', 'https://townofsmyrna.org/live/index.php'),
                        ('Town of Smyrna: Parks &amp; Facilities',
                         'https://townofsmyrna.org/departments/parks_recreation/parks_facilities/index.php'),
                        ('Town of Smyrna: Greenway System',
                         'https://townofsmyrna.org/departments/parks_recreation/greenway_system/index.php'),
                        ('Town of Smyrna: Annual Events', 'https://townofsmyrna.org/live/annual_events.php'),
                        ('Smyrna Airport: About Us', 'https://www.smyrnaairport.com/about-us'),
                        ('Nissan: 40 years of people, product and purpose',
                         'https://usa.nissannews.com/en-US/releases/40-years-of-people-product-and-purpose'),
                        ('MTIDA Smyrna community data profile 2026',
                         'https://www.mtida.org/images/uploads/county_files/Smyrna_Rutherford_County_2026.pdf')]},
 'spring-hill': {'intro': 'Spring Hill is a city about 30 miles south of Nashville that sits in two counties, Maury and Williamson. Once a '
                          'farm town, it changed when the General Motors plant arrived, and it still keeps Civil War history close at '
                          'hand.',
                 'areas': [('Main Street', 'The historic street where Rippa Villa stands on the Spring Hill battlefield.'),
                           ('Town Center Parkway', 'The civic center of Spring Hill, home to City Hall.'),
                           ('Port Royal Road',
                            'A corridor with Fischer Park and its splash pad, plus a stop on the WeGo commuter bus route.'),
                           ('Reserve Boulevard and Kedron',
                            'A medical and services area near Saturn Parkway with the TriStar Spring Hill ER, Maury Regional Spring Hill '
                            'and the public library on Kedron Parkway.'),
                           ('Williamson County side',
                            'The northern part of the city that falls in Williamson County, served by Williamson County Schools and home '
                            'to Summit High School.')],
                 'sections': [('Getting around',
                               ['Interstate 65 is the nearest interstate, and US 31 and State Route 396 also serve the city.',
                                'WeGo Public Transit&rsquo;s route 95 Spring Hill/Franklin runs weekday commuter buses to Franklin and '
                                'downtown Nashville, with no weekend or holiday service.',
                                'Nashville International Airport is about 36 miles away, while Maury County Regional Airport serves small '
                                'planes about 22 miles from town.',
                                'CSX freight rail serves the area.']),
                              ('Where people work',
                               ['GM&rsquo;s Spring Hill manufacturing complex, opened in 1990, includes vehicle assembly, metal stamping '
                                'and engine plants, and in 2022 GM called it its largest facility in North America.',
                                'The city credits the GM plant, first built for Saturn, with turning Spring Hill from a farming town into '
                                'a manufacturing center.',
                                'Swiss medical device maker Medacta chose Spring Hill for its North American headquarters.',
                                'Other large employers on the regional list for Maury and Williamson counties include Ryder Logistics, '
                                'Magna Seating and Armada Nutrition.']),
                              ('Parks and the outdoors',
                               ['Fischer Park on Port Royal Road has a splash pad, a half-mile walking trail, sports fields, courts and '
                                'covered pavilions.',
                                'Evans Park has the Barkley Dog Park, baseball fields and the Casey&rsquo;s Castle Memorial Butterfly '
                                'Garden.',
                                'Harvey Park offers a quarter-mile walking trail, a playground and picnic shelters, and the Walnut Street '
                                'Skatepark has a concrete skate area and a wooden mini halfpipe.',
                                'In 2017 the city accepted the historic Rippa Villa property, preserving the home and about 98 acres of '
                                'park space.']),
                              ('Schools, colleges and hospitals',
                               ['Which school district serves a home depends on the county: Maury County Public Schools covers the Maury '
                                'County side, and Williamson County Schools covers the Williamson County side.',
                                'Summit High School, a Williamson County school in Spring Hill, opened in 2010.',
                                'The TriStar Spring Hill ER on Reserve Boulevard is open around the clock, and Maury Regional Spring Hill '
                                'offers urgent care, OB-GYN care, physical therapy and an outpatient surgery center.']),
                              ('Events and local life',
                               ['The city&rsquo;s Parks and Recreation Department puts on the annual Spring Hill Christmas Parade.',
                                'The Battle of Spring Hill on November 29, 1864, set the stage for the Battle of Franklin the next day, '
                                'and the city offers video and virtual tours of the battlefield.',
                                'Rippa Villa, an 1850s Greek Revival mansion on the battlefield, is open for tours run by the Battle of '
                                'Franklin Trust.',
                                'The Spring Hill Public Library, a city department on Kedron Parkway, keeps a calendar of programs for all '
                                'ages.']),
                              ('Good to know before you move',
                               ['Spring Hill lies in both Maury and Williamson counties, so the school district depends on which side of '
                                'the county line an address falls.',
                                'Lochridge Farm in Spring Hill is a Tennessee Century Farm, kept in one family for more than 100 years, a '
                                'reminder of the town&rsquo;s farming roots.',
                                'City Hall is on Town Center Parkway, and the city runs its own public library and parks system.'])],
                 'faq': [('Is Spring Hill in Maury County or Williamson County?',
                          'Both. The city sits within Maury and Williamson counties, and schools are run by Maury County Public Schools or '
                          'Williamson County Schools depending on the side.'),
                         ('Is there a hospital in Spring Hill?',
                          'Spring Hill has the 24-hour TriStar Spring Hill ER on Reserve Boulevard and Maury Regional Spring Hill '
                          'outpatient services.')],
                 'sources': [('City of Spring Hill: City History', 'https://springhilltn.org/104/City-History'),
                             ('City of Spring Hill: Parks', 'https://springhilltn.org/210/Parks'),
                             ('City of Spring Hill: Battle of Spring Hill', 'https://springhilltn.org/426/Battle-of-Spring-Hill'),
                             ('MTIDA Spring Hill community data profile 2026',
                              'https://www.mtida.org/images/uploads/county_files/Spring_Hill_Maury_County_2026.pdf'),
                             ('General Motors: Cadillac LYRIQ launch at Spring Hill',
                              'https://news.gm.com/home.detail.html/Pages/news/us/en/2022/mar/0321-lyriq.html'),
                             ('TriStar Spring Hill ER', 'https://tristarhealth.com/locations/tristar-spring-hill-er'),
                             ('Battle of Franklin Trust: Rippa Villa', 'https://boft.org/rippavilla')]}}

# ---- Second batch: the next eight towns by search visibility (reviewed 2026-12-30)
REVIEWED = dict.fromkeys(('kingsport', 'gatlinburg', 'bristol', 'lebanon', 'cookeville', 'greeneville', 'rogersville', 'athens'), '2026-12-30')
ECD = 'Tennessee Department of Economic and Community Development: '
CITIES.update({
 'kingsport': {
  'intro': 'Kingsport was laid out as a planned industrial city. In 1915 its developers set aside separate areas for business, industry and homes, '
           'and hired planner John Nolen of Cambridge, Massachusetts, to design a city for 50,000 people. Eastman, founded here in 1920, still has its '
           'world headquarters in town.',
  'areas': [('Church Circle and Broad Street', 'The heart of the original plan, with six streets radiating from a small park and Broad Street running into it.'),
            ('Shelby Street area', 'Close to downtown, with early stucco and brick cottages designed by local architect Allen Dryden Sr. Some are still homes and others are now shops and offices.'),
            ('Colonial Heights', 'A residential area on the city&rsquo;s southeast side, near Warriors&rsquo; Path State Park.'),
            ('Along the Greenbelt', 'Homes, parks, schools and shopping areas linked by the city&rsquo;s paved walking and cycling path.')],
  'sections': [
   ('Getting around', ['Interstate 26 begins at Kingsport and meets I-81 just south of the city. U.S. 11W and U.S. 23 cross in town.',
     'Kingsport Area Transit Service (KATS) runs five weekday bus routes and a Dial-A-Ride van service from its station on East Main Street.',
     'Tri-Cities Airport, in Sullivan County, is the nearest airport with airline flights.']),
   ('Where people work', ['Eastman is the largest employer on the state&rsquo;s list for Sullivan County, with more than 6,000 workers.',
     'Holston Valley Medical Center, Kingsport City Schools and BAE Systems, which runs the ordnance plant, are also among the county&rsquo;s biggest employers.',
     'Domtar makes recycled linerboard at its Kingsport mill.']),
   ('Parks and the outdoors', ['Bays Mountain Park covers 3,550 acres, with hiking and biking trails, animal habitats, a planetarium and a 44-acre lake.',
     'The Kingsport Greenbelt is a paved path of about 10 miles through streams, marsh and meadows, with distance markers every half mile.',
     'The Kingsport Aquatic Center has indoor and outdoor pools.']),
   ('Schools, colleges and hospitals', ['Kingsport City Schools runs Dobyns-Bennett High School and two middle schools, Ross N. Robinson and John Sevier.',
     'Northeast State Community College and Lincoln Memorial University teach classes downtown at the Kingsport Academic Village.',
     'Ballad Health runs both hospitals in the city: Holston Valley Medical Center, a Level III trauma center, and Indian Path Community Hospital.']),
   ('Events and local life', ['Fun Fest is a week-long summer festival with concerts, a parade, an 8K race and a hot air balloon rally.',
     'Twilight Alive is a free summer concert series downtown, and Racks by the Tracks is the local barbecue festival.',
     'Symphony of the Mountains, a professional orchestra, performs across the region.']),
   ('Good to know before you move', ['Electricity comes from Appalachian Power rather than a TVA power company, which is unusual in Tennessee.',
     'City buses run on weekdays only, so weekend trips need a car.',
     'For the most serious injuries, Ballad Health&rsquo;s Level I trauma center is in Johnson City.'])],
  'faq': [('What is Kingsport, Tennessee known for?', 'Kingsport is known as an early planned industrial city and as the home of Eastman, which was founded here in 1920 and keeps its world headquarters in the city.'),
          ('Does Kingsport have public transportation?', 'Yes. Kingsport Area Transit Service runs five weekday bus routes, plus a Dial-A-Ride van service.')],
  'sources': [('National Register of Historic Places: Church Circle District', 'https://npgallery.nps.gov/GetAsset/4643c5cb-b474-43b6-8be7-1df0c8d1228f'),
              ('Eastman: History', 'https://www.eastman.com/en/who-we-are/history'), ('Kingsport Area Transit Service', 'https://kingsporttransit.org/'),
              ('Bays Mountain Park', 'https://www.baysmountain.com/'), ('Kingsport Parks and Recreation: Greenbelt', 'https://www.kingsportparksandrecreation.org/parks/kingsport-greenbelt/'),
              ('Ballad Health: Trauma', 'https://balladhealth.org/medical-services/trauma'), (ECD + 'Sullivan County', 'https://tnecd.com/counties/sullivan/')]},
 'gatlinburg': {
  'intro': 'Gatlinburg is a small mountain town at the edge of Great Smoky Mountains National Park. Settlers called it White Oak Flats. The name changed '
           'in 1856, when the post office was set up and took the name of storekeeper Radford Gatlin. Tourism drives almost everything here.',
  'areas': [('Downtown and the Parkway', 'The busy visitor strip along U.S. 441, with shops, attractions, the SkyLift and the relocated Ogle cabin from the town&rsquo;s first settlers.'),
            ('Arts and Crafts Community', 'An 8-mile loop on the north side of town, established in 1937, with more than 100 artists and craftspeople.'),
            ('Cartertown', 'A district of Gatlinburg away from the main Parkway strip.'),
            ('The Sugarlands', 'The valley just south of town, inside the national park.')],
  'sections': [
   ('Getting around', ['U.S. 441 runs through the middle of town and on into the national park. U.S. 321 heads east toward Cosby and Newport.',
     'The city&rsquo;s own trolley system started in 1980 with six trolleys and now has more than 20. It is free to ride, and every trolley has a wheelchair lift.',
     'McGhee Tyson Airport, near Knoxville, is about 45 miles from the Gatlinburg entrance to the park.']),
   ('Where people work', ['Hotels, restaurants, shops and attractions make up most of the local economy.',
     'Ober Mountain, above town, is Tennessee&rsquo;s only ski resort.',
     'Local makers sell their own work in the Arts and Crafts Community, which is a designated Tennessee heritage arts and crafts trail.']),
   ('Parks and the outdoors', ['Great Smoky Mountains National Park begins at the edge of town and has its headquarters just outside it.',
     'Little River Road branches west at the Sugarlands and runs about 25 miles to Townsend.',
     'The Spring Wildflower Pilgrimage brings guided walks to the Smokies each spring.']),
   ('Schools, colleges and hospitals', ['Sevier County Schools runs Pi Beta Phi Elementary and Gatlinburg-Pittman High School.',
     'Pi Beta Phi takes its name from the women&rsquo;s fraternity that opened a school here in 1912 with 13 students.',
     'Arrowmont School of Arts and Crafts grew out of a summer workshop started in 1945 and now teaches crafts at a national level.',
     'The nearest hospital is LeConte Medical Center in Sevierville, part of Covenant Health, with an emergency department and a birthing unit.']),
   ('Events and local life', ['The Fourth of July Midnight Parade opens Independence Day.',
     'Winter Magic lights the town through the cold months, and the Fantasy of Lights Christmas Parade runs in the same season.',
     'The Gatlinburg Craftsmen&rsquo;s Fair and the Harvest Festival are fall fixtures.']),
   ('Good to know before you move', ['Nearly two-thirds of the town&rsquo;s housing units were counted as vacant in the 2020 Census, a sign of how many are vacation rentals.',
     'Traffic on the Parkway is heavy in peak season, so many locals plan errands around it.',
     'In November 2016 a wildfire spread from the park into Gatlinburg. It killed 14 people and damaged or destroyed more than 2,400 structures, so ask about fire risk and insurance for homes on wooded slopes.',
     'Thinking of a cold-weather visit first? See our <a href="/blog/gatlinburg-in-winter/">guide to Gatlinburg in winter</a>.'])],
  'faq': [('Is the Gatlinburg trolley free?', 'Yes. The city runs the trolley and it is free to ride. All trolleys are equipped with wheelchair lifts.'),
          ('Is there a hospital in Gatlinburg?', 'The nearest hospital is LeConte Medical Center in Sevierville, which has an emergency department.')],
  'sources': [('Visit Gatlinburg: History and Culture', 'https://www.gatlinburg.com/plan/about-gatlinburg/history-and-culture/'),
              ('Gatlinburg Trolley', 'https://www.gatlinburg.com/things-to-do/trolley/policies/'),
              ('National Park Service: Directions to the Smokies', 'https://www.nps.gov/grsm/planyourvisit/directions.htm'),
              ('LeConte Medical Center', 'https://covenanthealth.com/leconte/about'),
              ('Visit Gatlinburg: Seasonal Events', 'https://www.gatlinburg.com/events/seasonal-events/')]},
 'bristol': {
  'intro': 'Bristol is two cities that share a downtown. The state line runs along State Street, with Bristol, Tennessee, on the south side and Bristol, '
           'Virginia, on the north. The town began in 1852, when Joseph R. Anderson bought 100 acres that straddled the line and chose its name.',
  'areas': [('Downtown and State Street', 'The shared main street, with shops, restaurants, the restored Paramount theater and the Birthplace of Country Music Museum.'),
            ('Bristol, Virginia', 'The twin city on the north side of State Street, with its own government, schools and taxes.'),
            ('The Pinnacle and medical center area', 'A newer retail district near Bristol Regional Medical Center.'),
            ('Steele Creek', 'The side of town around the city&rsquo;s biggest park, with a lake and golf course.')],
  'sections': [
   ('Getting around', ['Bristol Tennessee Transit runs weekday buses and paratransit from the Downtown Transfer Center on State Street.',
     'Bristol, Virginia, runs its own weekday buses from the same transfer center, so riders can change between the two systems.',
     'Tri-Cities Airport, in Sullivan County, is the nearest airport with airline flights.']),
   ('Where people work', ['Bristol Regional Medical Center is one of the largest employers in Sullivan County.',
     'Alpha Metallurgical Resources, a coal producer, is based in Bristol.',
     'Bristol Motor Speedway brings in two NASCAR race weekends a year, and the dragway next door hosts a national drag racing event.']),
   ('Parks and the outdoors', ['Steele Creek Park covers about 2,200 acres, which is large for a city park. It has a lake, miles of hiking trails, a nature center and a golf course.',
     'South Holston Lake, on the Tennessee&ndash;Virginia line, is popular for boating and fishing, and the river below the dam is known for fly fishing.',
     'The Virginia Creeper Trail, a 34-mile rail trail through Abingdon and Damascus, is a short drive into Virginia. Check for closed sections before you go.']),
   ('Schools, colleges and hospitals', ['Bristol Tennessee City Schools serves nearly all of the city, with Tennessee High School as its high school. A few areas fall in the Sullivan County district.',
     'King University is a private university in the city.',
     'Bristol Regional Medical Center, part of Ballad Health, is a Level III trauma center.']),
   ('Events and local life', ['Bristol Rhythm &amp; Roots Reunion fills State Street with music stages for three days each September.',
     'The 1927 Bristol Sessions, recorded here, are why the city calls itself the birthplace of country music.',
     'Border Bash is a free summer concert series downtown, and Speedway in Lights is the holiday light show at the track.']),
   ('Good to know before you move', ['Check which state an address is in. Taxes, schools, voting and driver&rsquo;s licenses all depend on the side of the line.',
     'Bristol Tennessee Essential Services sells electricity, fiber internet, TV and phone service.',
     'Race weekends at the speedway bring very large crowds and heavy traffic.'])],
  'faq': [('Is Bristol in Tennessee or Virginia?', 'Both. Bristol, Tennessee, and Bristol, Virginia, are separate cities that share a downtown. The state line runs along State Street.'),
          ('Why is Bristol called the birthplace of country music?', 'Because of the 1927 Bristol Sessions, a set of influential early country recordings made in the city. The Birthplace of Country Music Museum downtown tells the story.')],
  'sources': [('City of Bristol, Tennessee: History', 'https://www.bristoltn.gov/389/History-of-Bristol'),
              ('King University: Experience Bristol', 'https://king.edu/student-life/experience-bristol/'),
              ('City of Bristol, Virginia: Transit', 'https://bristolva.gov/196/Transit'), ('BTES', 'https://www.btes.net/'),
              ('Ballad Health: Trauma', 'https://balladhealth.org/medical-services/trauma'), (ECD + 'Sullivan County', 'https://tnecd.com/counties/sullivan/')]},
 'lebanon': {
  'intro': 'Lebanon is the seat of Wilson County, about 30 miles east of Nashville. It took its name from the biblical cedars of Lebanon, and locals still '
           'call it Cedar City for the red cedars that grow nearby. It is the eastern end of the WeGo Star commuter train.',
  'areas': [('Historic downtown and the Square', 'The old public square, with the Capitol Theatre, local shops and painted murals.'),
            ('The Mill', 'A former mill on the National Register of Historic Places, now redeveloped for mixed uses and events.'),
            ('Cumberland University area', 'The neighborhood around a private university founded in 1842.'),
            ('Five Oaks', 'A 506-acre golf course community off Highway 70.')],
  'sections': [
   ('Getting around', ['Interstate 40 passes the south side of the city, and I-840 branches off just to the west. U.S. 70 and U.S. 231 cross in town.',
     'The WeGo Star train runs from Lebanon to downtown Nashville on weekdays.',
     'Nashville International Airport is about 25 miles away. Lebanon also has its own small municipal airport.']),
   ('Where people work', ['Cracker Barrel started in Lebanon in 1969 and still has its headquarters here.',
     'Warehouses and distribution centers lead the list of large employers. Amazon, GEODIS, CEVA Logistics and FedEx Supply Chain are near the top for the Lebanon and Wilson County area.',
     'Lochinvar, which makes water heaters and boilers, is based in the city.']),
   ('Parks and the outdoors', ['Cedars of Lebanon State Park has about 1,000 acres for recreation, next to a much larger state forest.',
     'Don Fox Community Park and Baird Park are the main city parks, and the Cedar City walking trails run through town.',
     'The Jimmy Floyd Center is the city&rsquo;s fitness and recreation center.']),
   ('Schools, colleges and hospitals', ['Lebanon Special School District covers pre-K through eighth grade, with five elementary and two middle schools.',
     'High school students move to Lebanon High School, which Wilson County Schools runs.',
     'Vanderbilt Wilson County Hospital on West Baddour Parkway is a Level III trauma center and offers maternity care.']),
   ('Events and local life', ['The Wilson County&ndash;Tennessee State Fair is held each August at the James E. Ward Agricultural Center.',
     'Fiddlers Grove, on the same grounds, is a re-created historic village.',
     'The Square hosts community events for Halloween and Christmas.',
     'Nashville Superspeedway, south of the city, hosts NASCAR races.']),
   ('Good to know before you move', ['Most children in the city change school systems after eighth grade, moving from the city district to a county high school.',
     'Middle Tennessee Electric supplies power. The city runs the gas, water and sewer systems.',
     'The train is built around weekday commuting, so check the timetable before you count on it for evenings or weekends.'])],
  'faq': [('Is there a train from Lebanon, TN to Nashville?', 'Yes. The WeGo Star commuter train runs on weekdays between Lebanon and Riverfront Station in downtown Nashville.'),
          ('Is Cracker Barrel from Lebanon, Tennessee?', 'Yes. The first Cracker Barrel opened in Lebanon in 1969, and the company still has its headquarters in the city.')],
  'sources': [('City of Lebanon: Tourism', 'https://lebanontn.org/668/Tourism-in-Lebanon'),
              ('MTIDA Lebanon and Wilson County data profile', 'https://www.mtida.org/images/uploads/county_files/Lebanon_Wilson_County_2026.pdf'),
              ('Lebanon Special School District', 'https://www.lssd.org/'),
              ('WeGo Public Transit: WeGo Star', 'https://www.wegotransit.com/ride/transit-services/train/'),
              ('Vanderbilt Wilson County Hospital', 'https://www.vanderbilthealth.com/hospital/vanderbilt-wilson-county-hospital')]},
 'cookeville': {
  'intro': 'Cookeville is the largest city in the Upper Cumberland and the seat of Putnam County. It sits where I-40 meets Highway 111, about 80 miles east '
           'of Nashville and 102 miles west of Knoxville. The city says about 20,000 people from the region travel in each day.',
  'areas': [('West Side', 'The historic downtown district around the 1909 railroad depot, with locally owned shops and restaurants.'),
            ('Around Dogwood Park', 'The civic side of downtown, home to the park&rsquo;s outdoor performance pavilion.'),
            ('Tennessee Tech area', 'The university campus and the streets around it.'),
            ('Cane Creek', 'The area around Cane Creek Park, a 300-acre city park with a 56-acre lake.')],
  'sections': [
   ('Getting around', ['I-40 runs along the south side of the city, and Highway 111 leads south to Chattanooga, about 98 miles away.',
     'Go Upper Cumberland buses run set routes in the city. A sister service, Pick-Up Upper Cumberland, offers same-day rides booked by app.',
     'Daily Connect Upper Cumberland buses go to Nashville, Murfreesboro and Nashville International Airport.']),
   ('Where people work', ['Averitt Express, the trucking company, is the largest private employer on the regional industry list, with more than 1,000 workers.',
     'Atmus Filtration, Academy Sports + Outdoors, Ficosa and Milwaukee Tool are other major employers.',
     'Tennessee Tech and Cookeville Regional Medical Center anchor education and health care jobs.']),
   ('Parks and the outdoors', ['The city counts more than 150 waterfalls within 40 miles, including those at Burgess Falls and Cummins Falls state parks.',
     'The Tennessee Central Heritage Rail Trail runs just over 4 miles from the Cookeville Depot Museum to Algood.',
     'Three Army Corps of Engineers lakes are about half an hour away by car.']),
   ('Schools, colleges and hospitals', ['Putnam County runs one public school system for the city and county.',
     'Tennessee Tech began in 1909 as Dixie College and became a state school in 1915. It is best known for engineering and other technical programs.',
     'Volunteer State Community College also has a Cookeville campus.',
     'Cookeville Regional Medical Center is the largest hospital in the region.']),
   ('Events and local life', ['The Cookeville Performing Arts Center hosts touring shows and local theater.',
     'The Tech Community Symphony has performed since 1963.',
     'Shakespeare in the Park and the Brown Bag Lunch Concerts are local traditions, and Dogwood Park has an outdoor performance pavilion.']),
   ('Good to know before you move', ['City residents get electricity from the city&rsquo;s own power department. Upper Cumberland Electric Membership Corporation serves homes outside it.',
     'The city also runs water, sewer and natural gas.',
     'A powerful EF4 tornado struck the west side of the Cookeville area on March 3, 2020, killing 19 people. Have a shelter plan and see our <a href="/blog/tennessee-tornado-season/">tornado season guide</a>.'])],
  'faq': [('What is Cookeville, Tennessee known for?', 'Cookeville is known for Tennessee Tech University and for its waterfalls. The city counts more than 150 within 40 miles.'),
          ('How far is Cookeville from Nashville?', 'About 80 miles east along I-40. Connect Upper Cumberland also runs daily buses to Nashville and its airport.')],
  'sources': [('City of Cookeville: About Cookeville', 'https://cookeville-tn.gov/414/About-Cookeville'),
              ('MTIDA Cookeville and Putnam County data profile', 'https://www.mtida.org/images/uploads/county_files/Cookeville_Putnam_County_2026.pdf'),
              ('Tennessee Tech: Getting Around Town', 'https://tntech.edu/parking/city-transportation.php'),
              ('TrailLink: Tennessee Central Heritage Rail Trail', 'https://www.traillink.com/trail/tennessee-central-heritage-rail-trail')]},
 'greeneville': {
  'intro': 'Greeneville is the seat of Greene County and the hometown of Andrew Johnson, the 17th president. It was named for Revolutionary War general '
           'Nathanael Greene, which explains the extra &ldquo;e&rdquo;. Before Tennessee existed, it was the capital of the short-lived State of Franklin.',
  'areas': [('Historic downtown', 'Main Street and the blocks around it, with the General Morgan Inn, the Dickson-Williams Mansion and the Greene County history museum.'),
            ('Andrew Johnson sites', 'The National Park Service visitor center, Johnson&rsquo;s homestead and the national cemetery where he is buried, all in town.'),
            ('Tusculum', 'A separate small city next door, home to Tusculum University, with a Greeneville mailing address.')],
  'sections': [
   ('Getting around', ['U.S. 11E and U.S. 321 run through town, and state routes link Greeneville to I-81.',
     'NET Trans offers same-day, app-booked rides within Greeneville and Tusculum, plus advance-booked trips to the rest of the region.',
     'NET Trans is a book-ahead service rather than a bus on set routes, so most people drive.']),
   ('Where people work', ['Manufacturing leads. The state&rsquo;s list of top Greene County employers is headed by ERMCO, with about 1,900 workers in Greeneville.',
     'John Deere builds power equipment here, and Parker-Hannifin also has a plant in town.',
     'Walmart&rsquo;s distribution center and SumiRiko Tennessee are large employers in nearby Midway.']),
   ('Parks and the outdoors', ['Hardin Park, Highland Hills Park and Veterans Memorial Park are among the town&rsquo;s parks.',
     'Dogwood Park has the Ginny Kidwell Amphitheater for outdoor shows.',
     'Davy Crockett was born nearby on the Nolichucky River, where a state park marks the site.']),
   ('Schools, colleges and hospitals', ['Greeneville City Schools runs four elementary schools, a middle school and Greeneville High School. Greene County Schools serves the area outside town.',
     'Walters State Community College has its Niswonger Campus on North College Street, with health programs and a law enforcement academy.',
     'Greeneville Community Hospital, part of Ballad Health, has 140 beds, an emergency department and a birth center.']),
   ('Events and local life', ['August 8 is marked here as Emancipation Day. By tradition it is the day Andrew Johnson freed the people he enslaved.',
     'The Greeneville Flyboys play summer college baseball at Pioneer Park.',
     'The Greene County Fair and a Fourth of July parade are yearly fixtures.']),
   ('Good to know before you move', ['Greeneville Energy Authority supplies electricity in town and across Greene County.',
     'Town and county have separate school systems, so check which one serves an address.',
     'Tornadoes do reach these valleys. In April 2011 a deadly outbreak hit the Camp Creek area south of town.'])],
  'faq': [('Which president is from Greeneville, Tennessee?', 'Andrew Johnson, the 17th president. He worked as a tailor in Greeneville, began his political career here and is buried in the national cemetery in town.'),
          ('Why is Greeneville spelled with an extra e?', 'The town is named for Revolutionary War general Nathanael Greene, whose last name ends in e.')],
  'sources': [('National Park Service: Andrew Johnson National Historic Site', 'https://www.nps.gov/anjo/index.htm'),
              ('National Park Service: Nearby Attractions', 'https://www.nps.gov/anjo/planyourvisit/nearbyattractions.htm'),
              ('Ballad Health: Greeneville Community Hospital', 'https://www.balladhealth.org/hospitals/takoma-regional-greeneville'),
              ('Walters State: Niswonger Campus', 'https://ws.edu/campuses/greeneville/index.aspx'),
              ('TVA: Greeneville Energy Authority', 'https://tva.com/energy/public-power-partnerships/local-power-companies/lpc/greeneville-light-and-power-system'),
              (ECD + 'Greene County', 'https://tnecd.com/counties/greene/')]},
 'rogersville': {
  'intro': 'Rogersville is the seat of Hawkins County and one of the oldest towns in Tennessee. It was named for Joseph Rogers, whose land was chosen for the '
           'county courthouse, and was established in 1789. Its Main Street followed the Great Wilderness Road.',
  'areas': [('Main Street historic district', 'The old center of town, listed on the National Register of Historic Places, with the courthouse square and the Hale Springs Inn.'),
            ('Crockett Spring Park', 'The site of the first settlement, with Rogers Tavern and the cemetery where Davy Crockett&rsquo;s grandparents are buried.'),
            ('The depot', 'A restored 1890 Southern Railway station that holds the Tennessee Newspaper and Printing Museum.'),
            ('Swift and Price sites', 'Landmarks of Black education, including the Price Public Community Center and Swift Museum.')],
  'sections': [
   ('Getting around', ['U.S. 11W passes through town. Kingsport is about 28 miles to the northeast and Knoxville about 65 miles to the southwest.',
     'No interstate reaches Rogersville, which keeps it quiet but makes a car essential.']),
   ('Where people work', ['The Hawkins County school system is the largest employer on the state&rsquo;s county list, with about 1,100 staff.',
     'Dodge Industrial, Walmart and the county government are among the bigger employers in Rogersville itself.',
     'Many of the area&rsquo;s factory jobs are elsewhere in the county, at plants in Church Hill, Surgoinsville and Bulls Gap.']),
   ('Parks and the outdoors', ['Rogersville City Park has a pool, ballfields, courts, playgrounds, an amphitheater and walking trails.',
     'Crockett Spring Park is also an arboretum.',
     'The Holston River runs just south of town.']),
   ('Schools, colleges and hospitals', ['The town has its own one-school district, Rogersville City School, for pre-K through eighth grade.',
     'Older students go to Cherokee High School, run by Hawkins County Schools.',
     'Hawkins County Memorial Hospital, part of Ballad Health, has a 24-hour emergency department and transfers patients who need more specialized care.']),
   ('Events and local life', ['Heritage Days, each October, brings craft vendors, Appalachian music and living history to downtown.',
     'Main Street hosts monthly cruise-ins from May through October.',
     'The Fourth of July celebration at the city park draws visitors from across the region.']),
   ('Good to know before you move', ['Holston Electric Cooperative, based on West Main Street, supplies the electricity. The town runs water and sewer service.',
     'Tennessee&rsquo;s first newspaper, the Knoxville Gazette, was printed here in 1791 before it moved to Knoxville.',
     'Kingsport is the nearest larger city for bigger hospitals and more shopping.'])],
  'faq': [('What is Rogersville, Tennessee known for?', 'Rogersville is known for its historic Main Street and for printing Tennessee&rsquo;s first newspaper, the Knoxville Gazette, in 1791. Its Heritage Days festival is held each October.'),
          ('Does Rogersville have its own school district?', 'Yes. Rogersville City School is its own district for pre-K through eighth grade. High school students attend Cherokee High School in the Hawkins County system.')],
  'sources': [('Hawkins County: History', 'https://hawkinscountytn.gov/history.html'),
              ('Blue Ridge Country: Rogersville on the Rise', 'https://blueridgecountry.com/travel/rogersville-on-the-rise/'),
              ('MTAS: Rogersville', 'https://www.mtas.tennessee.edu/directories/cities/rogersville'),
              ('TVA: Holston Electric Cooperative', 'https://tva.com/energy/public-power-partnerships/local-power-companies/lpc/holston-electric-cooperative'),
              ('Ballad Health: Hawkins County Memorial Hospital', 'https://www.balladhealth.org/location/hawkins-county-memorial-hospital'),
              (ECD + 'Hawkins County', 'https://tnecd.com/counties/hawkins/')]},
 'athens': {
  'intro': 'Athens is the seat of McMinn County, on the I-75 corridor between Chattanooga and Knoxville. The town dates to 1822. It is home to Tennessee '
           'Wesleyan University and Mayfield Dairy, and it is remembered for the 1946 &ldquo;Battle of Athens&rdquo;.',
  'areas': [('Downtown', 'The courthouse blocks and Market Park, which has a pavilion, a water wheel and an open lawn.'),
            ('Tennessee Wesleyan area', 'The university&rsquo;s 44-acre campus, right beside downtown.'),
            ('Decatur Pike', 'The west side of town, with Athens Regional Park, its fishing lakes and sports fields.'),
            ('Ingleside', 'Home to the city&rsquo;s outdoor pool, tennis and pickleball courts and skate park on Forrest Avenue.')],
  'sections': [
   ('Getting around', ['Interstate 75 passes just west of the city.',
     'SETHRA, the regional transit agency, serves McMinn County with set bus routes that can detour for riders, plus curb-to-curb trips.']),
   ('Where people work', ['DENSO makes auto parts in Athens and is the county&rsquo;s largest employer, with about 1,800 workers on the state&rsquo;s list.',
     'Mayfield Dairy, which grew from a family dairy started in 1870, employs about 530.',
     'Adient, ABB and Heil Trailer also have plants in the city.']),
   ('Parks and the outdoors', ['The Eureka Trail is a gravel path on an old rail line between Athens and Englewood. It is open to walkers, cyclists and horse riders.',
     'Athens Regional Park covers 165 acres, with a 3-mile nature and mountain bike trail, fishing lakes, disc golf and a splash pad.',
     'The Cherokee National Forest lies to the east.']),
   ('Schools, colleges and hospitals', ['Athens City Schools runs a primary, an intermediate and a middle school. Students then move to the McMinn County system for high school.',
     'Tennessee Wesleyan University was founded in 1857 and has more than 1,100 students.',
     'Cleveland State Community College shares the McMinn Higher Education Center in Athens with the local college of applied technology.',
     'Starr Regional Medical Center on West Madison Avenue is the city&rsquo;s hospital.']),
   ('Events and local life', ['MooFest celebrates the town&rsquo;s dairy history on the first Saturday in June.',
     'Pumpkintown takes over downtown on the second Saturday in October.',
     'The McMinn County Living Heritage Museum has more than 7,000 artifacts and an exhibit on the Battle of Athens.',
     'The Mayfield Dairy Visitor Center sells ice cream and gifts. Check ahead on plant tours, which have not always been offered.']),
   ('Good to know before you move', ['Athens Utilities Board handles electricity, natural gas, water and sewer, so there is one local company to call.',
     'City and county run separate school systems, and only the county has a high school.',
     'The Battle of Athens was an armed standoff on August 1, 1946. World War II veterans forced local officials to give up ballot boxes they had taken into the jail, and the veterans&rsquo; ticket won.'])],
  'faq': [('What was the Battle of Athens, Tennessee?', 'On August 1, 1946, World War II veterans exchanged gunfire with local officials who had barricaded themselves in the county jail with ballot boxes. The officials surrendered, the votes were counted and the veterans&rsquo; ticket won. People were injured, but no one was killed.'),
          ('What college is in Athens, Tennessee?', 'Tennessee Wesleyan University, a private university founded in 1857. Cleveland State Community College and a college of applied technology also teach in Athens.')],
  'sources': [('City of Athens: Our History', 'https://cityofathenstn.com/our-history/'),
              ('City of Athens: Parks', 'https://cityofathenstn.com/city-parks/'), ('City of Athens: Public Schools', 'https://cityofathenstn.com/public-schools/'),
              ('City of Athens: General FAQs', 'https://cityofathenstn.com/general-faqs/'),
              ('Southeast Tennessee: Explore Athens', 'https://www.southeasttennessee.com/explore-athens/'),
              ('TVA: Athens Utilities Board', 'https://tva.com/energy/public-power-partnerships/local-power-companies/lpc/athens-utilities-board'),
              (ECD + 'McMinn County', 'https://tnecd.com/counties/mcminn/')]},
})

for _k, _v in CITIES.items():
    _v['updated'] = REVIEWED.get(_k, UPDATED)
json.dump(CITIES, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'city_local.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'Wrote {len(CITIES)} local guides.')
