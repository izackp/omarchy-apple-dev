//
//  Order+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Order+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Order (CoreDataProperties)

+ (NSFetchRequest<Order *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) Cls *photos;
@property (nullable, nonatomic, copy) NSURL *photos7;
@property (nullable, nonatomic, retain) NSData *delta;
@property (nullable, nonatomic, copy) NSUUID *items;
@property (nullable, nonatomic, retain) NSSet *y7;
@property (nullable, nonatomic, copy) NSNumber *count6;
@property (nullable, nonatomic, retain) NSSet<Dog *> *x8;

@end

@interface Order (CoreDataGeneratedAccessors)

- (void)addX8Object:(Dog *)value;
- (void)removeX8Object:(Dog *)value;
- (void)addX8:(NSSet<Dog *> *)values;
- (void)removeX8:(NSSet<Dog *> *)values;

@end

NS_ASSUME_NONNULL_END
