//
//  Pet+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Pet.h"


NS_ASSUME_NONNULL_BEGIN

@interface Pet (CoreDataProperties)

+ (NSFetchRequest<Pet *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSURL *name;
@property (nullable, nonatomic, copy) NSNumber *items;
@property (nullable, nonatomic, retain) NSSet<Pet *> *beta;

@end

@interface Pet (CoreDataGeneratedAccessors)

- (void)addBetaObject:(Pet *)value;
- (void)removeBetaObject:(Pet *)value;
- (void)addBeta:(NSSet<Pet *> *)values;
- (void)removeBeta:(NSSet<Pet *> *)values;

@end

NS_ASSUME_NONNULL_END
