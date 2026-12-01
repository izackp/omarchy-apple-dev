//
//  Person+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Mm.Person+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Person (CoreDataProperties)

+ (NSFetchRequest<Person *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t value21;
@property (nullable, nonatomic, copy) NSUUID *Cap;
@property (nullable, nonatomic, retain) Shop *parent4;
@property (nullable, nonatomic, retain) NSSet<Log *> *my_rel;
@property (nullable, nonatomic, retain) Shop *alpha;

@end

@interface Person (CoreDataGeneratedAccessors)

- (void)addMy_relObject:(Log *)value;
- (void)removeMy_relObject:(Log *)value;
- (void)addMy_rel:(NSSet<Log *> *)values;
- (void)removeMy_rel:(NSSet<Log *> *)values;

@end

NS_ASSUME_NONNULL_END
