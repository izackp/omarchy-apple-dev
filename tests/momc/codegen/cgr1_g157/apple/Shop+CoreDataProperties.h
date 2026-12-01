//
//  Shop+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Shop+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Shop (CoreDataProperties)

+ (NSFetchRequest<Shop *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *a;
@property (nonatomic) double gamma;
@property (nullable, nonatomic, retain) Shop *ID;
@property (nullable, nonatomic, retain) NSSet<Log *> *NSThing;
@property (nullable, nonatomic, retain) NSSet<Node *> *class_;

@end

@interface Shop (CoreDataGeneratedAccessors)

- (void)addNSThingObject:(Log *)value;
- (void)removeNSThingObject:(Log *)value;
- (void)addNSThing:(NSSet<Log *> *)values;
- (void)removeNSThing:(NSSet<Log *> *)values;

- (void)addClass_Object:(Node *)value;
- (void)removeClass_Object:(Node *)value;
- (void)addClass_:(NSSet<Node *> *)values;
- (void)removeClass_:(NSSet<Node *> *)values;

@end

NS_ASSUME_NONNULL_END
