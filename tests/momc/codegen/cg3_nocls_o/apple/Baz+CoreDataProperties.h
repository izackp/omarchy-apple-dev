//
//  Baz+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Baz+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Baz (CoreDataProperties)

+ (NSFetchRequest<Baz *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) NSManagedObject *b;
@property (nullable, nonatomic, retain) NSSet<Baz *> *c;

@end

@interface Baz (CoreDataGeneratedAccessors)

- (void)addCObject:(Baz *)value;
- (void)removeCObject:(Baz *)value;
- (void)addC:(NSSet<Baz *> *)values;
- (void)removeC:(NSSet<Baz *> *)values;

@end

NS_ASSUME_NONNULL_END
